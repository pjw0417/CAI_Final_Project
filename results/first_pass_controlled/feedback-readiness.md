# Feedback readiness check

This checks file consistency and approval status. Human reviewers must still judge cue accuracy and semantic answer leakage.

| Task set | Unique initial responses | Approved | Pending/issues | No-final-text split calls |
| --- | ---: | ---: | ---: | ---: |
| math | 143 | 143 | 0 | 35 |
| gsm8k | 50 | 48 | 2 | 0 |
| theoremqa | 53 | 45 | 8 | 41 |
| mmlu | 120 | 115 | 5 | 12 |
| hotpotqa | 20 | 19 | 1 | 79 |
| humaneval | 82 | 82 | 0 | 7 |
| mbpp | 114 | 90 | 24 | 26 |
| **Total** | **582** | **542** | **40** | **200** |

## math issues

No issues found.

## gsm8k issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 14 | `f3342d12689b` | not approved (classification: reference_or_evaluator_issue) |
| 43 | `f70afd99e194` | not approved (classification: reference_or_evaluator_issue) |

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

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 57 | `9e24bc7d250f` | not approved (classification: incorrect_unlocated) |
| 58 | `5dccca1eccdf` | not approved (classification: incorrect_unlocated) |
| 60 | `933d824fb669` | not approved (classification: incorrect_unlocated) |
| 67 | `9446994725db` | not approved (classification: reference_or_evaluator_issue) |
| 57 | `f74109bf6d1d` | not approved (classification: incorrect_unlocated) |

## hotpotqa issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 35 | `453fe9b29c2a` | not approved (classification: unscorable) |

## humaneval issues

No issues found.

## mbpp issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 1 | `8df1696e8362` | not approved (classification: incorrect_unlocated) |
| 7 | `d13218c50394` | not approved (classification: incorrect_unlocated) |
| 9 | `c391a881005f` | not approved (classification: incorrect_unlocated) |
| 14 | `b0d3049f13eb` | not approved (classification: incorrect_unlocated) |
| 21 | `9c5556902169` | not approved (classification: incorrect_unlocated) |
| 26 | `a087409f9cbe` | not approved (classification: incorrect_unlocated) |
| 28 | `45df09789103` | not approved (classification: incorrect_unlocated) |
| 29 | `32f723adc27f` | not approved (classification: incorrect_unlocated) |
| 30 | `7a2245d58231` | not approved (classification: incorrect_unlocated) |
| 31 | `c7a0c5889005` | not approved (classification: incorrect_unlocated) |
| 36 | `5ae05717f08a` | not approved (classification: incorrect_unlocated) |
| 39 | `a0a5301ad18b` | not approved (classification: incorrect_located) |
| 48 | `5a8352d815c4` | not approved (classification: incorrect_unlocated) |
| 59 | `8eb42e94fd28` | not approved (classification: incorrect_unlocated) |
| 62 | `57bd4bd32064` | not approved (classification: incorrect_unlocated) |
| 68 | `8f37579c6616` | not approved (classification: incorrect_unlocated) |
| 76 | `62191d6446f6` | not approved (classification: incorrect_unlocated) |
| 78 | `d2f42ece8915` | not approved (classification: incorrect_unlocated) |
| 83 | `3444f234bcc3` | not approved (classification: incorrect_unlocated) |
| 88 | `c29a2b6bad3d` | not approved (classification: incorrect_unlocated) |
| 7 | `be5350691bae` | not approved (classification: incorrect_unlocated) |
| 21 | `e4b8ffce1a60` | not approved (classification: incorrect_unlocated) |
| 29 | `350238a96d29` | not approved (classification: incorrect_unlocated) |
| 76 | `9a843ed57d40` | not approved (classification: incorrect_unlocated) |

**Status: NOT READY**
