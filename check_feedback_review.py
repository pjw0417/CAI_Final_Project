"""Read-only readiness check for the informative-feedback second pass."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from mint_scoring import SETS

NEUTRAL = "No specific error was identified. Verify your reasoning and final answer."
SPLITS = ("75_25", "50_50", "25_75")
ALLOWED = {"correct", "incorrect_located"}


def rows(path):
    if not path.exists():
        raise ValueError(f"Missing {path}")
    with path.open() as source:
        return [json.loads(line) for line in source if line.strip()]


def unique_keyed(items, path):
    result = {}
    for row in items:
        key = (row["task_id"], row["initial_sha256"])
        if key in result:
            raise ValueError(f"Duplicate key {key} in {path}")
        result[key] = row
    return result


def inspect_set(root, task_set):
    folder = root / task_set
    expected = {}
    no_text = 0
    for split in SPLITS:
        latest = {row["task_id"]: row for row in rows(folder / f"{split}.jsonl")}
        for row in latest.values():
            content = row["initial"].get("content")
            if not content:
                no_text += 1
                continue
            key = (row["task_id"], hashlib.sha256(content.encode("utf-8")).hexdigest())
            expected[key] = row
    feedback_path = folder / "feedback.jsonl"
    audit_path = folder / "feedback-review-audit.jsonl"
    feedback = unique_keyed(rows(feedback_path), feedback_path)
    audit = unique_keyed(rows(audit_path), audit_path)
    problems = []
    for key in sorted(set(expected) - set(feedback)):
        problems.append((key, "missing feedback"))
    for key in sorted(set(expected) - set(audit)):
        problems.append((key, "missing audit decision"))
    for key in sorted(set(feedback) - set(expected)):
        problems.append((key, "feedback has no matching saved initial response"))
    for key in sorted(set(audit) - set(expected)):
        problems.append((key, "audit has no matching saved initial response"))
    counts = Counter()
    for key, source in expected.items():
        cue_row, decision = feedback.get(key), audit.get(key)
        if cue_row is None or decision is None:
            continue
        status = decision.get("classification")
        cue = cue_row.get("feedback", "").strip()
        reviewed = cue_row.get("reviewed")
        counts[status] += 1
        if reviewed is not True:
            problems.append((key, f"not approved (classification: {status})"))
            continue
        if status not in ALLOWED:
            problems.append((key, f"approved while unresolved: {status}"))
            continue
        before = len(problems)
        if status == "correct" and cue != NEUTRAL:
            problems.append((key, "correct answer lacks standard neutral cue"))
        if status == "incorrect_located" and (not cue or cue == NEUTRAL):
            problems.append((key, "located error lacks specific cue"))
        reference = str(source["reference"]).strip()
        if len(reference) >= 4 and reference.casefold() in cue.casefold():
            problems.append((key, "possible reference-answer leakage"))
        if task_set == "mmlu" and re.search(r"\b(?:option|choice)\s*[A-D]\b", cue, re.I):
            problems.append((key, "cue names an option letter"))
        if task_set in {"humaneval", "mbpp"} and ("assert " in cue or "check(" in cue):
            problems.append((key, "cue may reveal a coding test"))
        if len(problems) == before:
            counts["approved"] += 1
    return len(expected), no_text, counts, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("results/first_pass_controlled"))
    parser.add_argument("--task-set", choices=("all", *SETS), default="all")
    parser.add_argument("--output", type=Path, help="Markdown checklist; defaults to ROOT/feedback-readiness.md for all or ROOT/TASK_SET/feedback-readiness.md for one set")
    args = parser.parse_args()
    selected = SETS if args.task_set == "all" else (args.task_set,)
    lines = ["# Feedback readiness check", "",
             "This checks file consistency and approval status. Human reviewers must still judge cue accuracy and semantic answer leakage.", "",
             "| Task set | Unique initial responses | Approved | Pending/issues | No-final-text split calls |",
             "| --- | ---: | ---: | ---: | ---: |"]
    any_problems = False
    details = []
    totals = Counter()
    for task_set in selected:
        try:
            total, no_text, counts, problems = inspect_set(args.root, task_set)
        except (ValueError, KeyError, json.JSONDecodeError) as error:
            total, no_text, counts, problems = 0, 0, Counter(), [(("—", "—"), str(error))]
        any_problems |= bool(problems)
        lines.append(f"| {task_set} | {total} | {counts['approved']} | {len(problems)} | {no_text} |")
        totals.update({"responses": total, "approved": counts["approved"], "issues": len(problems), "no_text": no_text})
        details += ["", f"## {task_set} issues", ""]
        if problems:
            details += ["| Task | Hash prefix | Issue |", "| ---: | --- | --- |"]
            for (task_id, digest), issue in problems:
                details.append(f"| {task_id} | `{str(digest)[:12]}` | {issue} |")
        else:
            details.append("No issues found.")
    if len(selected) > 1:
        lines.append(f"| **Total** | **{totals['responses']}** | **{totals['approved']}** | **{totals['issues']}** | **{totals['no_text']}** |")
    lines += details
    lines += ["", "**Status: " + ("NOT READY" if any_problems else "FILE CHECKS PASSED; human audit still required") + "**", ""]
    output = args.output or (args.root / "feedback-readiness.md" if args.task_set == "all" else args.root / args.task_set / "feedback-readiness.md")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines))
    print(f"Wrote {output}")
    print("\n".join(lines[:6+len(selected)+(1 if len(selected) > 1 else 0)]))
    if any_problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
