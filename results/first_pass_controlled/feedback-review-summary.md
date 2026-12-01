# Feedback review summary

Snapshot: 2026-12-01. Run `python3 check_feedback_review.py` for the current readiness status. This summary lists pending decisions and their audit evidence.

| Task set | Unique responses | Approved | Pending | No-final-text split calls |
| --- | ---: | ---: | ---: | ---: |
| math | 143 | 143 | 0 | 35 |
| gsm8k | 50 | 50 | 0 | 0 |
| theoremqa | 53 | 53 | 0 | 41 |
| mmlu | 120 | 120 | 0 | 12 |
| hotpotqa | 20 | 20 | 0 | 79 |
| humaneval | 82 | 82 | 0 | 7 |
| mbpp | 114 | 110 | 4 | 26 |

## math: pending decisions

None.

## gsm8k: pending decisions

None.

## theoremqa: pending decisions

None.

## mmlu: pending decisions

None.

## hotpotqa: pending decisions

None.

## humaneval: pending decisions

None.

## mbpp: pending decisions

| Task | Hash prefix | Classification | Reason |
| ---: | --- | --- | --- |
| 9 | `c391a881005f` | reference_or_evaluator_issue | The task description asks for a difference but gives a Boolean example; the saved checks do not establish a consistent Boolean rule. The response uses an equality test, which cannot be judged against a clear public specification. |
| 28 | `45df09789103` | reference_or_evaluator_issue | The response returns a distinct pair whose LCM is in range. The saved checks require a particular pair even when another valid pair meets the stated requirement; no tie-breaking rule is given. |
| 36 | `5ae05717f08a` | reference_or_evaluator_issue | The allowed operations are not specified. Several operation sets fit the public example but imply different minimum counts, so the response cannot be corrected from the prompt alone. |
| 88 | `c29a2b6bad3d` | reference_or_evaluator_issue | The response computes the smallest n whose factorial is divisible by x. A saved check expects a value whose factorial is not divisible by its input, contradicting the task definition. |
