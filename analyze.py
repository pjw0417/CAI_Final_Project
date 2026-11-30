"""Analyze pilot runs, one controlled task set, or all controlled task sets."""
import argparse
import json
import random
import statistics
from pathlib import Path

from controlled_experiments import read_jsonl
from mint_scoring import DATA_ROOT, CODE_SETS, SETS, grade
from pilot_math import grade_call, tasks
from report_charts import CONDITIONS, write_bars, write_heatmap

def percentile(values, fraction):
    """Linear interpolation at fraction * (n - 1)."""
    ordered = sorted(values)
    if not ordered:
        return None
    position = fraction * (len(ordered) - 1)
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


def fmt(value, digits=0):
    return "—" if value is None else f"{value:,.{digits}f}"


def load_run(path):
    rows = []
    with path.open() as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                if not isinstance(row, dict) or "task_id" not in row or "initial" not in row:
                    raise ValueError("missing task_id or initial")
                for stage in ("initial", "generic_review"):
                    grade_call(row.get(stage), row["reference"])
                rows.append(row)
            except (ValueError, json.JSONDecodeError) as error:
                raise ValueError(f"{path}:{number}: {error}") from error
    if not rows:
        raise ValueError(f"{path}: no result records")
    ids = [str(row["task_id"]) for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError(f"{path}: duplicate task IDs")
    return rows


def status(call):
    if call is None:
        return "skipped"
    if call.get("correct") is True:
        return "correct"
    if call.get("correct") is False:
        return "incorrect"
    return "unscored"


def answer(call):
    return "" if call is None else str(call.get("answer") or "")


def stage_stats(rows, key):
    calls = [row.get(key) for row in rows if row.get(key) is not None]
    tokens = [call.get("usage", {}).get("completion_tokens") for call in calls]
    tokens = [value for value in tokens if isinstance(value, (int, float))]
    seconds = [call.get("seconds") for call in calls]
    seconds = [value for value in seconds if isinstance(value, (int, float))]
    return {
        "calls": len(calls), "correct": sum(status(call) == "correct" for call in calls),
        "incorrect": sum(status(call) == "incorrect" for call in calls),
        "unscored": sum(status(call) == "unscored" for call in calls),
        "capped": sum(call.get("finish_reason") == "length" for call in calls),
        "p50": percentile(tokens, .5), "p95": percentile(tokens, .95),
        "max": max(tokens, default=None), "mean_seconds": statistics.mean(seconds) if seconds else None,
        "total_tokens": sum(tokens),
    }


def summarize(path, rows, detail_limit):
    lines = [f"## {path.name}", ""]
    limits = sorted({str(row.get("max_tokens", "unknown")) for row in rows})
    models = sorted({str(row.get("model", "unknown")) for row in rows})
    lines += [f"Tasks: **{len(rows)}** · Model: {', '.join(models)} · Output limit: {', '.join(limits)} tokens per call", ""]
    lines += ["| Stage | Calls | Correct | Incorrect | Unscored | Hit limit | Tokens p50 / p95 / max | Total tokens | Mean seconds |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for label, key in (("Initial", "initial"), ("Generic review", "generic_review")):
        s = stage_stats(rows, key)
        lines.append(f"| {label} | {s['calls']} | {s['correct']} | {s['incorrect']} | {s['unscored']} | {s['capped']} | {fmt(s['p50'])} / {fmt(s['p95'])} / {fmt(s['max'])} | {fmt(s['total_tokens'])} | {fmt(s['mean_seconds'], 2)} |")
    lines.append("")
    transitions = {}
    for row in rows:
        pair = (status(row.get("initial")), status(row.get("generic_review")))
        transitions[pair] = transitions.get(pair, 0) + 1
    lines += ["**Initial → review outcomes:** " + "; ".join(f"{a} → {b}: {count}" for (a, b), count in sorted(transitions.items())), ""]
    changed = [row for row in rows if row.get("generic_review") is not None and answer(row.get("initial")) != answer(row.get("generic_review"))]
    lines.append(f"Review changed the extracted answer on **{len(changed)}** task(s).")
    if changed:
        lines += ["", "| Task | Initial | Review | Initial grade → review grade |", "| ---: | --- | --- | --- |"]
        for row in changed[:detail_limit]:
            lines.append(f"| {row['task_id']} | `{answer(row.get('initial'))}` | `{answer(row.get('generic_review'))}` | {status(row.get('initial'))} → {status(row.get('generic_review'))} |")
        if len(changed) > detail_limit:
            lines.append(f"| … | {len(changed) - detail_limit} more changed answers | | |")
    flagged = [row for row in rows if any(call is not None and (call.get("correct") is not True or call.get("finish_reason") == "length") for call in (row.get("initial"), row.get("generic_review"))) or row.get("generic_review") is None]
    lines += ["", f"**Tasks to inspect:** {len(flagged)}", "", "| Task | Initial | Review | Initial tokens | Review tokens |", "| ---: | --- | --- | ---: | ---: |"]
    for row in flagged[:detail_limit]:
        first, review = row.get("initial"), row.get("generic_review")
        def label(call):
            return status(call) + (" (limit)" if call and call.get("finish_reason") == "length" else "")
        lines.append(f"| {row['task_id']} | {label(first)} | {label(review)} | {(first or {}).get('usage', {}).get('completion_tokens', '—')} | {(review or {}).get('usage', {}).get('completion_tokens', '—')} |")
    if len(flagged) > detail_limit:
        lines.append(f"| … | {len(flagged) - detail_limit} more flagged tasks | | | |")
    lines += ["", "Correctness is provisional exact numeric scoring. Unscored answers are excluded from graded accuracy; tasks that hit the limit remain in the attempted-task denominator. Review results cover only tasks where a review call occurred.", ""]
    return lines



def scored(call, row, task_lookup):
    if row["task_set"] in CODE_SETS:
        return call  # Tests were run and saved during inference.
    return grade(call, row["task_set"], task_lookup[row["task_id"]])


def outcome(row, task_lookup):
    return scored(row.get("revision") or row["initial"], row, task_lookup)["correct"] is True


def usage(row):
    return sum((call or {}).get("usage", {}).get("completion_tokens", 0) or 0
               for call in (row.get("initial"), row.get("revision")))


def paired(a, b, task_lookup):
    ids = sorted(set(a) & set(b))
    if not ids:
        return None
    diffs = [int(outcome(a[i], task_lookup)) - int(outcome(b[i], task_lookup)) for i in ids]
    rng = random.Random(42)
    draws = sorted(sum(rng.choice(diffs) for _ in diffs) / len(diffs) for _ in range(10000))
    return len(ids), sum(diffs) / len(diffs), draws[249], draws[9749]




def analyze_pilot(args):
    if args.detail_limit < 1:
        raise ValueError("--detail-limit must be positive")
    files = args.files or sorted(args.root.glob("*.jsonl"))
    if not files:
        raise ValueError(f"No pilot JSONL files found in {args.root}; pass one or more paths")
    lines = ["# MINT math pilot report", "", "Answers are regraded in memory with the current pilot extractor. Source JSONL files are unchanged.", ""]
    runs = [(path, load_run(path)) for path in files]
    for path, rows in runs:
        lines.extend(summarize(path, rows, args.detail_limit))
    if len(runs) > 1:
        lines += ["## Across runs", "", "| Run | Tasks | Initial correct / attempted | Initial hit limit | Review correct / calls |", "| --- | ---: | ---: | ---: | ---: |"]
        for path, rows in runs:
            initial, review = stage_stats(rows, "initial"), stage_stats(rows, "generic_review")
            lines.append(f"| {path.name} | {len(rows)} | {initial['correct']}/{len(rows)} | {initial['capped']} | {review['correct']}/{review['calls']} |")
        lines += ["", "Runs may use different task counts or token limits. Compare accuracy only on the same tasks with the same scoring rule; this table is descriptive.", ""]
    report = "\n".join(lines)
    output = args.output or args.root / "pilot-report.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report)
    print(f"Wrote {output}")


def analyze_task(args):
    task_set = args.task_set
    directory = args.root / task_set
    if not (DATA_ROOT / task_set / "test_prompts.json").exists():
        raise ValueError(f"Unknown task set: {task_set}")
    task_lookup = {row["id"]: row for row in tasks(DATA_ROOT / task_set / "test_prompts.json", 10**9)}
    runs = {name: read_jsonl(directory / f"{name}.jsonl", snapshots=True) for name in CONDITIONS}
    if not any(runs.values()):
        raise ValueError(f"No controlled result files found in {directory}")
    for rows in runs.values():
        for row in rows.values():
            row.setdefault("task_set", task_set)
    output = args.output or directory / "report.md"
    chart = args.chart or directory / "accuracy.svg"
    lines = [f"# {task_set} controlled experiment report", "",
             "Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.", "",
             f"![Final accuracy by condition]({chart.name})", ""]
    lines += ["", "## Initial answers (before feedback)", "", "| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for name in ("75_25", "50_50", "25_75", "single_full"):
        records = list(runs[name].values())
        if not records:
            continue
        grades = [scored(r["initial"], r, task_lookup)["correct"] for r in records]
        hits = sum(r["initial"].get("finish_reason") == "length" for r in records)
        tokens = sum((r["initial"].get("usage") or {}).get("completion_tokens", 0) or 0 for r in records)
        lines.append(f"| {name} | {len(records)} | {sum(g is True for g in grades)} | {sum(g is False for g in grades)} | {sum(g is None for g in grades)} | {hits} | {tokens} |")
    lines += ["", "## Completed conditions", "",
              "| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    chart_rows = []
    for name, rows in runs.items():
        complete = [r for r in rows.values() if name == "single_full" or r.get("revision") is not None]
        if not complete:
            continue
        first_grade = [scored(r["initial"], r, task_lookup)["correct"] for r in complete]
        last_grade = [scored(r.get("revision") or r["initial"], r, task_lookup)["correct"] for r in complete]
        first = [g is True for g in first_grade]
        last = [g is True for g in last_grade]
        unscored = sum(scored(r.get("revision") or r["initial"], r, task_lookup)["correct"] is None for r in complete)
        hits = sum(c.get("finish_reason") == "length" for r in complete for c in (r["initial"], r.get("revision")) if c)
        seconds = sum((c or {}).get("seconds", 0) for r in complete for c in (r["initial"], r.get("revision")))
        lines.append(f"| {name} | {len(complete)} | {sum(last)} | {sum(first)} | {sum(x is False and y is True for x,y in zip(first_grade,last_grade))} | {sum(x is None and y is True for x,y in zip(first_grade,last_grade))} | {sum(x is True and y is not True for x,y in zip(first_grade,last_grade))} | {unscored} | {hits} | {sum(map(usage, complete))} | {seconds:.1f} |")
        chart_rows.append((name, sum(last), len(complete)))
    lines += ["", "## Paired accuracy differences", "", "First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):", "",
              "| Comparison | Paired tasks | Difference | 95% CI |", "| --- | ---: | ---: | ---: |"]
    for left, right in (("50_50", "generic_50_50"), ("50_50", "single_full"), ("75_25", "50_50"), ("25_75", "50_50")):
        a = {i: r for i, r in runs[left].items() if r.get("revision") is not None}
        b = {i: r for i, r in runs[right].items() if right == "single_full" or r.get("revision") is not None}
        result = paired(a, b, task_lookup)
        if result:
            n, diff, lo, hi = result
            lines.append(f"| {left} − {right} | {n} | {diff:+.3f} | [{lo:+.3f}, {hi:+.3f}] |")
    if not chart_rows:
        lines.append("\nNo completed conditions yet.")
    lines += ["", "Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.", ""]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines))
    write_bars(chart, f"{task_set} final accuracy", chart_rows)
    print(f"Wrote {output} and {chart}")
    print("\n".join(lines))



def analyze_all(args):
    output = args.output or args.root / "all-report.md"
    chart = args.chart or args.root / "all-accuracy.svg"
    lines = ["# MINT controlled results across task sets", "",
             "Completed conditions only. Missing informative revisions are omitted. Counts use saved correctness fields and still require answer-format and reference audits. Generic review and single-answer rows can cover different task subsets, so use the paired per-set reports for comparisons.", "",
             f"![Accuracy by task set and condition]({chart.name})", "",
             "| Task set | Condition | Completed | Correct | Accuracy |",
             "| --- | --- | ---: | ---: | ---: |"]
    chart_rows = []
    for task_set in SETS:
        folder = args.root / task_set
        for condition in CONDITIONS:
            rows = read_jsonl(folder / f"{condition}.jsonl", snapshots=True)
            complete = [row for row in rows.values() if condition == "single_full" or row.get("revision") is not None]
            if not complete:
                continue
            correct = sum((row.get("revision") or row["initial"]).get("correct") is True for row in complete)
            lines.append(f"| {task_set} | {condition} | {len(complete)} | {correct} | {correct/len(complete):.1%} |")
            chart_rows.append((task_set, condition, correct, len(complete)))
    if not chart_rows:
        lines.append("\nNo completed conditions yet.")
    lines.append("")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines))
    write_heatmap(chart, chart_rows)
    print(f"Wrote {output} and {chart}")
    print("\n".join(lines))



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    pilot = sub.add_parser("pilot", help="Analyze pilot JSONL runs")
    pilot.add_argument("files", nargs="*", type=Path)
    pilot.add_argument("--root", type=Path, default=Path("results/pilot"))
    pilot.add_argument("--output", type=Path)
    pilot.add_argument("--detail-limit", type=int, default=20)
    task = sub.add_parser("task", help="Analyze one controlled task set")
    task.add_argument("task_set", choices=SETS)
    task.add_argument("--root", type=Path, default=Path("results/first_pass_controlled"))
    task.add_argument("--output", type=Path)
    task.add_argument("--chart", type=Path)
    all_runs = sub.add_parser("all", help="Analyze every controlled task set")
    all_runs.add_argument("--root", type=Path, default=Path("results/first_pass_controlled"))
    all_runs.add_argument("--output", type=Path)
    all_runs.add_argument("--chart", type=Path)
    args = parser.parse_args()
    try:
        {"pilot": analyze_pilot, "task": analyze_task, "all": analyze_all}[args.mode](args)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
