# Feedback review summary

Snapshot: 2026-12-01. Run `python3 check_feedback_review.py` for the current readiness status. This summary lists pending decisions and their audit evidence.

| Task set | Unique responses | Approved | Pending | No-final-text split calls |
| --- | ---: | ---: | ---: | ---: |
| math | 143 | 143 | 0 | 35 |
| gsm8k | 50 | 50 | 0 | 0 |
| theoremqa | 53 | 45 | 8 | 41 |
| mmlu | 120 | 120 | 0 | 12 |
| hotpotqa | 20 | 20 | 0 | 79 |
| humaneval | 82 | 82 | 0 | 7 |
| mbpp | 114 | 110 | 4 | 26 |

## math: pending decisions

None.

## gsm8k: pending decisions

None.

## theoremqa: pending decisions

| Task | Hash prefix | Classification | Reason |
| ---: | --- | --- | --- |
| 9 | `155497f812df` | reference_or_evaluator_issue | Model 0.18 = 1-e^-0.199 is exact; reference 0.2 is the linear approximation. |
| 9 | `93a77afb01c8` | reference_or_evaluator_issue | Model 0.18 = 1-e^-0.199 is exact; reference 0.2 is the linear approximation. |
| 21 | `0fe6dac53922` | reference_or_evaluator_issue | Question gives no point at which to measure elasticity; reference assumes x = 200. |
| 40 | `1aa4a46e48d6` | reference_or_evaluator_issue | Exact binomial tail is 0.0284, which the model matches; reference 0.023 is the normal approximation. |
| 40 | `c9ed1c5a0808` | reference_or_evaluator_issue | Exact binomial tail is 0.0284, which the model matches; reference 0.023 is the normal approximation. |
| 43 | `348df1c9f14c` | reference_or_evaluator_issue | Answer depends on whether buyers can tell good cars from lemons, which the question does not say. |
| 49 | `22c4c83303e8` | reference_or_evaluator_issue | Answer depends on the atom's area, which is not given; reference implies r of about 0.19 nm. |
| 49 | `dd49038a7c0d` | reference_or_evaluator_issue | Answer depends on the atom's area, which is not given; reference implies r of about 0.19 nm. |

## mmlu: pending decisions

None.

## hotpotqa: pending decisions

None.

## humaneval: pending decisions

None.

## mbpp: pending decisions

| Task | Hash prefix | Classification | Reason |
| ---: | --- | --- | --- |
| 9 | `c391a881005f` | incorrect_unlocated | Bad question, prompt asks for differences but references use a boolean output? |
| 28 | `45df09789103` | incorrect_unlocated | Prompt allows any valid pair, model returns correct answers that don't match the reference. |
| 36 | `5ae05717f08a` | incorrect_unlocated | Prompt never defines the allowed operations and tbh I have no idea what they are based on the reference. |
| 88 | `c29a2b6bad3d` | incorrect_unlocated | Reference looks wrong: for x=5 the test wants 4, but 4! isn't divisible by 5 (the smallest n is 5). Model's answer is mathematically right, so no honest specific cue. Needs a human call. |
