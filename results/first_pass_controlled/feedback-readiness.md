# Feedback readiness check

This checks file consistency and approval status. Human reviewers must still judge cue accuracy and semantic answer leakage.

| Task set | Unique initial responses | Approved | Pending/issues | No-final-text split calls |
| --- | ---: | ---: | ---: | ---: |
| math | 143 | 143 | 0 | 35 |
| gsm8k | 50 | 50 | 0 | 0 |
| theoremqa | 53 | 45 | 8 | 41 |
| mmlu | 120 | 120 | 0 | 12 |
| hotpotqa | 20 | 20 | 0 | 79 |
| humaneval | 82 | 82 | 0 | 7 |
| mbpp | 114 | 109 | 5 | 26 |
| **Total** | **582** | **569** | **13** | **200** |

## math issues

No issues found.

## gsm8k issues

No issues found.

## theoremqa issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 9 | `155497f812df` | not approved (classification: reference_or_evaluator_issue) |
| 21 | `0fe6dac53922` | not approved (classification: reference_or_evaluator_issue) |
| 40 | `1aa4a46e48d6` | not approved (classification: reference_or_evaluator_issue) |
| 49 | `22c4c83303e8` | not approved (classification: reference_or_evaluator_issue) |
| 9 | `93a77afb01c8` | not approved (classification: reference_or_evaluator_issue) |
| 40 | `c9ed1c5a0808` | not approved (classification: reference_or_evaluator_issue) |
| 43 | `348df1c9f14c` | not approved (classification: reference_or_evaluator_issue) |
| 49 | `dd49038a7c0d` | not approved (classification: reference_or_evaluator_issue) |

## mmlu issues

No issues found.

## hotpotqa issues

No issues found.

## humaneval issues

No issues found.

## mbpp issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 9 | `c391a881005f` | not approved (classification: incorrect_unlocated) |
| 28 | `45df09789103` | not approved (classification: incorrect_unlocated) |
| 36 | `5ae05717f08a` | not approved (classification: incorrect_unlocated) |
| 88 | `c29a2b6bad3d` | not approved (classification: incorrect_unlocated) |
| 56 | `515ef8529091` | cue may reveal a coding test |

**Status: NOT READY**
