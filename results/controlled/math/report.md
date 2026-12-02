# math controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 100 | 86 | 5 | 9 | 8 | 180029 |
| 50_50 | 100 | 86 | 4 | 10 | 9 | 153823 |
| 25_75 | 100 | 71 | 3 | 26 | 25 | 119891 |
| single_full | 100 | 90 | 5 | 5 | 4 | 179181 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 100 | 86 | 86.0% | 94 | 6 | 0 | 0 |
| 50_50 | 100 | 87 | 87.0% | 93 | 7 | 0 | 0 |
| 25_75 | 100 | 75 | 75.0% | 78 | 22 | 0 | 0 |
| generic_50_50 | 100 | 90 | 90.0% | 93 | 0 | 0 | 7 |
| single_full | 100 | 90 | 90.0% | 100 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 94 | 86 | 86 | 2 | 2 | 4 | 5 | 7 | 193308 | 1143.2 |
| 50_50 | 93 | 87 | 86 | 0 | 3 | 2 | 2 | 4 | 175065 | 1022.9 |
| 25_75 | 78 | 75 | 71 | 0 | 4 | 0 | 0 | 3 | 107614 | 624.8 |
| generic_50_50 | 93 | 90 | 86 | 1 | 3 | 0 | 0 | 2 | 170161 | 1182.7 |
| single_full | 100 | 90 | 90 | 0 | 0 | 0 | 5 | 4 | 179181 | 1254.2 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 93 | -0.032 | [-0.075, +0.000] |
| 50_50 − single_full | 93 | -0.011 | [-0.054, +0.022] |
| 75_25 − 50_50 | 76 | +0.000 | [-0.039, +0.039] |
| 25_75 − 50_50 | 76 | +0.000 | [+0.000, +0.000] |
| 75_25 − 25_75 | 76 | +0.000 | [-0.039, +0.039] |
| mean_informative − single_full | 76 | +0.013 | [-0.009, +0.044] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
