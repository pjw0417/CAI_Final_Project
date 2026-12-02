# theoremqa controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 49 | 27 | 6 | 16 | 11 | 125350 |
| 50_50 | 49 | 27 | 9 | 13 | 11 | 88488 |
| 25_75 | 49 | 23 | 5 | 21 | 19 | 60273 |
| single_full | 49 | 29 | 9 | 11 | 9 | 128573 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 49 | 25 | 51.0% | 38 | 11 | 0 | 0 |
| 50_50 | 49 | 28 | 57.1% | 38 | 11 | 0 | 0 |
| 25_75 | 49 | 24 | 49.0% | 30 | 19 | 0 | 0 |
| generic_50_50 | 49 | 27 | 55.1% | 38 | 0 | 0 | 11 |
| single_full | 49 | 29 | 59.2% | 49 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 38 | 25 | 27 | 0 | 2 | 4 | 5 | 5 | 87649 | 268.3 |
| 50_50 | 38 | 28 | 27 | 0 | 1 | 0 | 0 | 0 | 74727 | 227.6 |
| 25_75 | 30 | 24 | 23 | 0 | 1 | 0 | 0 | 0 | 34793 | 105.9 |
| generic_50_50 | 38 | 27 | 27 | 0 | 1 | 1 | 2 | 2 | 79765 | 244.4 |
| single_full | 49 | 29 | 29 | 0 | 0 | 0 | 11 | 9 | 128573 | 393.3 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 38 | +0.026 | [+0.000, +0.079] |
| 50_50 − single_full | 38 | +0.026 | [+0.000, +0.079] |
| 75_25 − 50_50 | 29 | -0.034 | [-0.103, +0.000] |
| 25_75 − 50_50 | 29 | +0.000 | [+0.000, +0.000] |
| 75_25 − 25_75 | 29 | -0.034 | [-0.103, +0.000] |
| mean_informative − single_full | 29 | +0.023 | [-0.034, +0.103] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
