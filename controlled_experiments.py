"""Run the three paired, fixed-ceiling MINT comparisons against vLLM.

Feedback is reviewed external input, keyed by task and the exact initial response.
No reference answer is sent to the tested model.
"""
import argparse
import hashlib
import json
from pathlib import Path

from pilot_math import call, tasks
from mint_scoring import DATA_ROOT, SETS, CODE_SETS, grade

PROMPT = "Solve this problem. End with your final answer in <answer>...</answer>.\n\n{prompt}"
CODE_PROMPT = "Write Python code that solves this task. Put only executable Python in a ```python code block.\n\n{prompt}"
GENERIC = "Review your answer for errors. End with your final answer in <answer>...</answer>."
NEUTRAL = "No specific error was identified. Verify your reasoning and final answer."
SPLITS = {"75_25": (3, 1), "50_50": (1, 1), "25_75": (1, 3)}


def digest(value):
    return hashlib.sha256((value or "").encode()).hexdigest()


def read_jsonl(path, snapshots=False):
    if not path.exists():
        return {}
    with path.open() as f:
        rows = [json.loads(line) for line in f if line.strip()]
    keys = [row["task_id"] for row in rows]
    if not snapshots and len(keys) != len(set(keys)):
        raise ValueError(f"Duplicate task IDs in {path}")
    return dict(zip(keys, rows))


def read_feedback(path):
    if not path.exists():
        return {}
    with path.open() as f:
        rows = [json.loads(line) for line in f if line.strip()]
    result = {}
    for row in rows:
        key = (row["task_id"], row["initial_sha256"])
        if key in result:
            raise ValueError(f"Duplicate feedback for {key}")
        result[key] = row
    return result


def validate_reviewed_feedback(feedback, audit_path, tasks_by_id):
    reviewed = {key: row for key, row in feedback.items() if row.get("reviewed") is True}
    if not reviewed:
        return
    if not audit_path.exists():
        raise ValueError(f"Reviewed feedback requires an audit file: {audit_path}")
    with audit_path.open() as source:
        audit_rows = [json.loads(line) for line in source if line.strip()]
    audit = {(row["task_id"], row["initial_sha256"]): row for row in audit_rows}
    if len(audit) != len(audit_rows):
        raise ValueError(f"Duplicate audit keys in {audit_path}")
    for key, row in reviewed.items():
        decision = audit.get(key)
        if not decision:
            raise ValueError(f"No audit decision for reviewed feedback {key}")
        classification = decision.get("classification")
        cue = row.get("feedback", "").strip()
        if classification == "correct" and cue != NEUTRAL:
            raise ValueError(f"Correct response {key} requires the neutral cue")
        if classification == "incorrect_located" and (not cue or cue == NEUTRAL):
            raise ValueError(f"Incorrect response {key} requires a specific cue")
        if classification not in ("correct", "incorrect_located"):
            raise ValueError(f"Unresolved response {key} cannot be marked reviewed: {classification}")
        reference = str(tasks_by_id[key[0]]["reference"]).strip()
        if len(reference) >= 4 and reference.casefold() in cue.casefold():
            raise ValueError(f"Possible reference leakage in reviewed feedback {key}")


def append(path, row):
    with path.open("a") as f:
        f.write(json.dumps(row) + "\n")
        f.flush()


def limits(total, split):
    a, b = SPLITS[split]
    first = total * a // (a + b)
    return first, total - first


def initial_messages(task, task_set):
    template = CODE_PROMPT if task_set in CODE_SETS else PROMPT
    return [{"role": "user", "content": template.format(prompt=task["prompt"])}]


def revision_messages(task, first, feedback, task_set):
    suffix = " Put only executable Python in a ```python code block." if task_set in CODE_SETS else " End with your final answer in <answer>...</answer>."
    return initial_messages(task, task_set) + [
        {"role": "assistant", "content": first["content"]},
        {"role": "user", "content": feedback + suffix},
    ]


def invoke(args, messages, ceiling, task):
    return grade(call(args.base_url, args.model, messages, ceiling, args.temperature), args.task_set, task, args.code_scoring)


def validate(row, task, args, condition):
    expected = (task["id"], task["prompt"], str(task["reference"]), args.model,
                args.temperature, args.total_tokens, condition, args.task_set)
    actual = (row["task_id"], row["prompt"], str(row["reference"]), row["model"],
              row["temperature"], row["total_tokens"], row["condition"], row.get("task_set", "math"))
    if actual != expected:
        raise ValueError(f"Existing result mismatch for task {task['id']} in {condition}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base-url", required=True)
    p.add_argument("--model", default="openai/gpt-oss-20b")
    p.add_argument("--task-set", choices=SETS, default="math")
    p.add_argument("--code-scoring", action="store_true", help="Execute generated code against benchmark tests; use only on a trusted node")
    p.add_argument("--data", type=Path, help="Override task file")
    p.add_argument("--count", type=int, default=0, help="0 means the entire test set")
    p.add_argument("--task-ids", type=Path, help="JSON array of fixed task IDs; defaults to all or first --count tasks")
    p.add_argument("--total-tokens", type=int, default=8192)
    p.add_argument("--temperature", type=float, default=0)
    p.add_argument("--results-dir", type=Path, help="Defaults to results/first_pass_controlled/TASK_SET")
    p.add_argument("--feedback", type=Path, help="Defaults to results/first_pass_controlled/TASK_SET/feedback.jsonl")
    args = p.parse_args()
    if args.task_set in CODE_SETS and not args.code_scoring:
        p.error("code task sets require --code-scoring for test execution")
    if args.total_tokens < 4 or args.count < 0:
        p.error("nonnegative count and total-token allowance >= 4 required")
    args.data = args.data or DATA_ROOT / args.task_set / "test_prompts.json"
    args.results_dir = args.results_dir or Path("results/first_pass_controlled") / args.task_set
    args.feedback = args.feedback or args.results_dir / "feedback.jsonl"
    all_tasks = tasks(args.data, 10**9)
    if not all_tasks:
        p.error(f"No tasks found in {args.data}")
    by_id = {task["id"]: task for task in all_tasks}
    ids = json.loads(args.task_ids.read_text()) if args.task_ids else [task["id"] for task in all_tasks[:args.count or None]]
    if len(ids) != len(set(ids)) or any(task_id not in by_id for task_id in ids):
        p.error("task IDs must be unique and present in the data")
    selected = [by_id[task_id] for task_id in ids]
    args.results_dir.mkdir(parents=True, exist_ok=True)
    feedback = read_feedback(args.feedback)
    validate_reviewed_feedback(feedback, args.feedback.parent / "feedback-review-audit.jsonl", by_id)
    files = {name: args.results_dir / (name + ".jsonl") for name in (*SPLITS, "generic_50_50", "single_full")}
    saved = {name: read_jsonl(path, snapshots=True) for name, path in files.items()}
    informative_new = 0
    for task in selected:
        for split in SPLITS:
            first_limit, second_limit = limits(args.total_tokens, split)
            row = saved[split].get(task["id"])
            if row:
                validate(row, task, args, split)
            else:
                first = invoke(args, initial_messages(task, args.task_set), first_limit, task)
                row = dict(task_set=args.task_set, task_id=task["id"], prompt=task["prompt"], reference=task["reference"],
                           model=args.model, temperature=args.temperature, total_tokens=args.total_tokens,
                           condition=split, initial_limit=first_limit, revision_limit=second_limit,
                           initial=first, revision=None, feedback=None)
                append(files[split], row)
                saved[split][task["id"]] = row
            if row["revision"] is None and row["initial"].get("content"):
                item = feedback.get((task["id"], digest(row["initial"]["content"])))
                if item and item.get("initial_sha256") == digest(row["initial"]["content"]) and item.get("reviewed") is True and item.get("feedback"):
                    # Append a new snapshot; loader below permits the latest snapshot for a task.
                    row = dict(row, feedback=item["feedback"], revision=invoke(args, revision_messages(task, row["initial"], item["feedback"], args.task_set), second_limit, task))
                    append(files[split], row)
                    saved[split][task["id"]] = row
                    informative_new += 1
        equal = saved["50_50"][task["id"]]
        row = saved["generic_50_50"].get(task["id"])
        if not row and equal["initial"].get("content"):
            row = dict(equal, condition="generic_50_50", feedback=GENERIC,
                       revision=invoke(args, revision_messages(task, equal["initial"], GENERIC, args.task_set), equal["revision_limit"], task))
            append(files["generic_50_50"], row)
            saved["generic_50_50"][task["id"]] = row
        elif row:
            validate(row, task, args, "generic_50_50")
            if digest(row["initial"].get("content")) != digest(equal["initial"].get("content")):
                raise ValueError(f"Generic review does not share task {task['id']} initial response")
        row = saved["single_full"].get(task["id"])
        if not row:
            row = dict(task_set=args.task_set, task_id=task["id"], prompt=task["prompt"], reference=task["reference"],
                       model=args.model, temperature=args.temperature, total_tokens=args.total_tokens,
                       condition="single_full", initial_limit=args.total_tokens, revision_limit=0,
                       initial=invoke(args, initial_messages(task, args.task_set), args.total_tokens, task),
                       revision=None, feedback=None)
            append(files["single_full"], row)
            saved["single_full"][task["id"]] = row
        else:
            validate(row, task, args, "single_full")
        print(f"task {task['id']}: saved calls checked", flush=True)
    missing = [(split, task["id"], digest(saved[split][task["id"]]["initial"].get("content")))
               for split in SPLITS for task in selected if saved[split][task["id"]]["revision"] is None and saved[split][task["id"]]["initial"].get("content")]
    completed = sum(saved[split][task["id"]]["revision"] is not None for split in SPLITS for task in selected)
    no_initial_text = sum(not saved[split][task["id"]]["initial"].get("content") for split in SPLITS for task in selected)
    print(f"Informative revisions: {completed}/{3 * len(selected)} complete ({informative_new} new this run); {len(missing)} awaiting reviewed feedback; {no_initial_text} lack initial final text.", flush=True)
    if missing:
        print(f"Add reviewed feedback to {args.feedback} with task_id, initial_sha256, reviewed=true, feedback:")
        for entry in missing:
            print(*entry)


if __name__ == "__main__":
    main()
