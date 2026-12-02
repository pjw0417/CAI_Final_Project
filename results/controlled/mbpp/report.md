# mbpp controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 91 | 52 | 32 | 7 | 7 | 121955 |
| 50_50 | 91 | 54 | 28 | 9 | 10 | 105144 |
| 25_75 | 91 | 50 | 31 | 10 | 14 | 84162 |
| single_full | 91 | 55 | 30 | 6 | 6 | 135676 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 91 | 75 | 82.4% | 80 | 7 | 4 | 0 |
| 50_50 | 91 | 70 | 76.9% | 78 | 9 | 4 | 0 |
| 25_75 | 91 | 70 | 76.9% | 77 | 10 | 4 | 0 |
| generic_50_50 | 91 | 54 | 59.3% | 82 | 0 | 0 | 9 |
| single_full | 91 | 55 | 60.4% | 91 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 80 | 75 | 52 | 23 | 0 | 0 | 0 | 0 | 106832 | 324.9 |
| 50_50 | 78 | 70 | 54 | 17 | 0 | 1 | 0 | 1 | 100446 | 304.4 |
| 25_75 | 77 | 70 | 50 | 20 | 0 | 0 | 0 | 4 | 95541 | 289.5 |
| generic_50_50 | 82 | 54 | 54 | 2 | 0 | 2 | 0 | 1 | 125153 | 378.2 |
| single_full | 91 | 55 | 55 | 0 | 0 | 0 | 6 | 6 | 135676 | 409.9 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 78 | +0.205 | [+0.103, +0.308] |
| 50_50 − single_full | 78 | +0.218 | [+0.115, +0.321] |
| 75_25 − 50_50 | 76 | +0.039 | [-0.013, +0.105] |
| 25_75 − 50_50 | 76 | +0.013 | [+0.000, +0.039] |
| 75_25 − 25_75 | 76 | +0.026 | [-0.026, +0.079] |
| mean_informative − single_full | 76 | +0.228 | [+0.140, +0.325] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
