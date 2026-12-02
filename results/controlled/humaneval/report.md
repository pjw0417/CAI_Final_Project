# humaneval controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 45 | 40 | 4 | 1 | 1 | 32897 |
| 50_50 | 45 | 40 | 2 | 3 | 3 | 35153 |
| 25_75 | 45 | 39 | 3 | 3 | 4 | 28790 |
| single_full | 45 | 41 | 2 | 2 | 2 | 46189 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 45 | 41 | 91.1% | 44 | 1 | 0 | 0 |
| 50_50 | 45 | 41 | 91.1% | 42 | 3 | 0 | 0 |
| 25_75 | 45 | 42 | 93.3% | 42 | 3 | 0 | 0 |
| generic_50_50 | 45 | 41 | 91.1% | 42 | 0 | 0 | 3 |
| single_full | 45 | 41 | 91.1% | 45 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 44 | 41 | 40 | 1 | 0 | 0 | 0 | 0 | 49168 | 151.6 |
| 50_50 | 42 | 41 | 40 | 2 | 0 | 1 | 1 | 1 | 44432 | 137.0 |
| 25_75 | 42 | 42 | 39 | 3 | 0 | 0 | 0 | 1 | 44049 | 135.3 |
| generic_50_50 | 42 | 41 | 40 | 2 | 0 | 1 | 1 | 1 | 53497 | 161.7 |
| single_full | 45 | 41 | 41 | 0 | 0 | 0 | 2 | 2 | 46189 | 139.7 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 42 | +0.000 | [-0.071, +0.071] |
| 50_50 − single_full | 42 | +0.024 | [-0.048, +0.119] |
| 75_25 − 50_50 | 42 | -0.024 | [-0.095, +0.048] |
| 25_75 − 50_50 | 42 | +0.024 | [+0.000, +0.071] |
| 75_25 − 25_75 | 42 | -0.048 | [-0.119, +0.000] |
| mean_informative − single_full | 42 | +0.024 | [-0.024, +0.087] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
