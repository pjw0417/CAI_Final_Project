"""MINT task scoring adapted to extracted final chat answers.

Decision rules follow mint-bench/mint/tasks/reasoning.py and codegen.py. The
chat-answer extractor and fenced-code handling are project-specific adapters.
"""
import ast
import operator
import json
import math
import re
import resource
import subprocess
import sys
import tempfile
from pathlib import Path

from pilot_math import extract_answer

DATA_ROOT = Path(__file__).parent / "mint-bench/data/processed"
SETS = ("math", "gsm8k", "theoremqa", "mmlu", "hotpotqa", "humaneval", "mbpp")
CODE_SETS = {"humaneval", "mbpp"}
FENCE = re.compile(r"```(?:python)?\s*\n(.*?)```", re.I | re.S)


ANSWER_LINE = re.compile(r"(?im)^\s*(?:\*\*)?\s*(?:final\s+)?answer\s*:\s*(.+?)\s*$")


def answer_text(content):
    """Adapt chat text to the answer passed to MINT Task.success."""
    answer = extract_answer(content)
    if answer:
        return answer
    content = content or ""
    explicit = [match for match in ANSWER_LINE.finditer(content) if len(content) - match.end() <= 300]
    if explicit:
        return explicit[-1].group(1).strip().strip("*` ") or None
    return None


def number(value):
    value = str(value).strip().replace(",", "").replace("\\%", "%")
    value = re.sub(r"\\text\s*\{[^}]*\}", "", value).strip()
    if value.endswith("%"):
        value = value[:-1].strip()
    if value.startswith("\\frac{"):
        match = re.fullmatch(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", value)
        if match:
            return float(match[1]) / float(match[2])
    if re.fullmatch(r"[-+]?\d+(?:\.\d+)?\s*/\s*[-+]?\d+(?:\.\d+)?", value):
        a, b = value.split("/")
        return float(a) / float(b)
    return float(value)


def code_text(content):
    if not content:
        return None
    blocks = FENCE.findall(content)
    return blocks[-1].strip("\n") if blocks else content.strip("\n")


def score_code(task_set, code, task):
    """Run benchmark tests in a timed, resource-limited child process.

    This is not a security sandbox. Use only on a trusted compute node.
    """
    if not code:
        return None
    if task_set == "humaneval":
        solution = code if re.search(r"\bdef\s+" + re.escape(task["entry_point"]) + r"\s*\(", code) else task["prompt"] + "\n" + code
        program = solution + "\n" + task["test"] + f"\ncheck({task['entry_point']})\n"
    else:
        program = code + "\n" + task["reference"] + "\n"
    with tempfile.TemporaryDirectory(prefix="mint-score-") as folder:
        script = Path(folder) / "check.py"
        script.write_text(program)
        try:
            def limits():
                resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
                resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))
            result = subprocess.run([sys.executable, "-I", str(script)], cwd=folder, preexec_fn=limits,
                                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, timeout=10, check=False)
            return result.returncode == 0
        except subprocess.TimeoutExpired:
            return False


def reasoning_success(reference, answer):
    """MINT ReasoningTask.compare_w_digits: 5% numeric, else substring."""
    reference, answer = str(reference).strip().lower(), answer.lower().strip()
    try:
        return abs(float(reference) - float(answer)) <= 0.05 * abs(float(reference))
    except ValueError:
        return reference in answer


def mmlu_options(prompt):
    """Port of MINT MultipleChoiceTask.extract_options."""
    options = {}
    for item in prompt.split("Options: ")[-1].split(" , "):
        parts = item.strip("[]' ").split(")")
        if len(parts) < 2:
            continue
        letter = parts[0].lower().strip()
        value = parts[1].lower().strip(".").replace(". Which option is correct?", "").replace(". Which one is correct?", "").strip()
        options[letter] = value
    return options


def mmlu_compare(reference, answer):
    """Port of MINT MultipleChoiceTask.compare_w_digits."""
    if reference.isdigit() and answer.isdigit():
        return abs(float(reference) - float(answer)) <= 0.05 * float(reference)
    return reference in answer


def mmlu_success(reference, answer, prompt):
    """Port of MINT MultipleChoiceTask.success, including its extraction rule."""
    reference = str(reference).strip().lower()
    solution = answer.lower().strip()
    # The source returns on the first iteration when 'a)' is absent.
    extracted = solution
    for letter in "abcdefghijklmnopqrstuvwxyz":
        if f"{letter})" in solution or f"{letter} )" in solution:
            extracted = letter
            break
        else:
            break
    if mmlu_compare(reference, extracted):
        return True
    options = mmlu_options(prompt)
    if reference not in options:
        return False
    correct_option = options[reference]
    wrong_options = list(options.values())
    for option in wrong_options:
        if option in correct_option:
            wrong_options.remove(option)
    for option in wrong_options:
        if mmlu_compare(option, extracted) or option in extracted:
            return False
    return mmlu_compare(correct_option, extracted) or correct_option in extracted


_BINOPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
           ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
           ast.Pow: operator.pow, ast.Mod: operator.mod}
_UNARYOPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def safe_expression(value):
    """Evaluate MINT's numeric/list expressions without Python eval."""
    node = ast.parse(value, mode="eval").body
    def walk(item):
        if isinstance(item, ast.Constant) and isinstance(item.value, (int, float, bool, str)):
            return item.value
        if isinstance(item, ast.Name) and item.id in ("True", "False"):
            return item.id == "True"
        if isinstance(item, (ast.List, ast.Tuple, ast.Set)):
            return [walk(x) for x in item.elts]
        if isinstance(item, ast.UnaryOp) and type(item.op) in _UNARYOPS:
            return _UNARYOPS[type(item.op)](walk(item.operand))
        if isinstance(item, ast.BinOp) and type(item.op) in _BINOPS:
            return _BINOPS[type(item.op)](walk(item.left), walk(item.right))
        if isinstance(item, ast.Call) and isinstance(item.func, ast.Attribute) and isinstance(item.func.value, ast.Name) and item.func.value.id == "math" and item.func.attr == "pow" and len(item.args) == 2:
            return math.pow(walk(item.args[0]), walk(item.args[1]))
        raise ValueError("Unsupported expression")
    return walk(node)


def theorem_prediction(answer):
    """Port the normalization in MINT TheoremqaTask.extract_answer."""
    prediction = answer
    if "=" in prediction:
        prediction = prediction.split("=")[-1].strip()
    if "≈" in prediction:
        prediction = prediction.split("≈")[-1].strip()
    prediction = prediction.replace("`", "").replace("$", "").replace("°", "")
    if prediction in ("true", "yes"):
        prediction = "True"
    elif prediction in ("false", "no"):
        prediction = "False"
    if "True" in prediction or "False" in prediction:
        prediction = "True" if "True" in prediction else "False"
    if "approximately" in prediction:
        prediction = prediction.replace("approximately", "").strip()
    if " or " in prediction:
        prediction = prediction.split(" or ")[0]
    if re.match(r"[-+]?(?:[\d,]*\.*\d+) [^0-9 ]+$", prediction):
        prediction = re.search(r"([-+]?(?:[\d,]*\.*\d+)) [^0-9 ]+$", prediction).group(1)
    if re.match(r"[^0-9 ]+ [-+]?(?:[\d,]*\.*\d+)$", prediction):
        prediction = re.search(r"[^0-9 ]+ ([-+]?(?:[\d,]*\.*\d+))$", prediction).group(1)
    if re.match(r"[-+]?(?:[\d,]*\.*\d+)[^\d]{1,2}$", prediction):
        prediction = re.search(r"([-+]?(?:[\d,]*\.*\d+))[^\d]{1,2}$", prediction).group(1)
    if re.match(r"[^-+\d]{1,2}(?:[\d,]*\.*\d+)$", prediction):
        prediction = re.search(r"[^-+\d]{1,2}((?:[\d,]*\.*\d+))$", prediction).group(1)
    prediction = re.sub(r"10\^(-?\d+)", r"math.pow(10, \1)", prediction).replace(" x ", "*").replace(" × ", "*")
    if re.fullmatch(r"^[-+]?(\d{1,3}(,\d{3})*|(\d+))(\.\d+)?$", prediction):
        prediction = prediction.replace(",", "")
    for letter in "abcd":
        if f"{letter})" in prediction or f"{letter} )" in prediction or prediction.lower().strip() == letter:
            prediction = f"({letter})"
            break
    match = re.search(r"\([a-d]\)", prediction)
    if match:
        prediction = repr(match.group(0))
    if not prediction:
        prediction = "0"
    try:
        return safe_expression(prediction)
    except (ValueError, SyntaxError, TypeError, ZeroDivisionError, OverflowError):
        return None


def theorem_number(prediction, reference):
    if isinstance(prediction, bool) or not isinstance(prediction, (int, float)):
        return False
    if isinstance(reference, float):
        return abs(prediction - reference) <= abs(reference) * 0.04
    return round(prediction) == reference


def theorem_success(answer, task):
    prediction = theorem_prediction(answer)
    reference, answer_type = task["reference"], task.get("answer_type")
    if answer_type in ("bool", "option", "Option"):
        return prediction == f"({reference})" or prediction == reference
    if answer_type in ("integer", "float"):
        return theorem_number(prediction, reference)
    if answer_type in ("list of integer", "list of float"):
        if not isinstance(prediction, list) or len(prediction) != len(reference):
            return False
        return all(theorem_number(a, b) for a, b in zip(sorted(prediction), sorted(reference)))
    return False


def score(task_set, content, task, code_scoring=False):
    """Return extracted answer and MINT-policy correctness, or None if absent."""
    if task_set in CODE_SETS:
        answer = code_text(content)
        return answer, score_code(task_set, answer, task) if code_scoring else None
    answer = answer_text(content)
    if answer is None:
        return None, None
    if task_set in {"math", "gsm8k", "hotpotqa"}:
        return answer, reasoning_success(task["reference"], answer)
    if task_set == "mmlu":
        return answer, mmlu_success(task["reference"], answer, task["prompt"])
    if task_set == "theoremqa":
        return answer, theorem_success(answer, task)
    raise ValueError(f"Unknown task set: {task_set}")


def grade(call, task_set, task, code_scoring=False):
    if call is None:
        return None
    call["answer"], call["correct"] = score(task_set, call.get("content"), task, code_scoring)
    return call
