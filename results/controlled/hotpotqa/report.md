# hotpotqa controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 43 | 7 | 7 | 29 | 24 | 175634 |
| 50_50 | 43 | 6 | 5 | 32 | 27 | 122738 |
| 25_75 | 43 | 6 | 4 | 33 | 28 | 65788 |
| single_full | 43 | 8 | 7 | 28 | 24 | 224830 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 43 | 6 | 14.0% | 19 | 24 | 0 | 0 |
| 50_50 | 43 | 6 | 14.0% | 16 | 27 | 0 | 0 |
| 25_75 | 43 | 6 | 14.0% | 15 | 28 | 0 | 0 |
| generic_50_50 | 43 | 8 | 18.6% | 16 | 0 | 0 | 27 |
| single_full | 43 | 8 | 18.6% | 43 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 19 | 6 | 7 | 0 | 0 | 1 | 6 | 1 | 37816 | 116.4 |
| 50_50 | 16 | 6 | 6 | 0 | 0 | 0 | 4 | 0 | 17428 | 53.4 |
| 25_75 | 15 | 6 | 6 | 0 | 0 | 0 | 4 | 0 | 13461 | 41.5 |
| generic_50_50 | 16 | 8 | 6 | 0 | 3 | 1 | 1 | 0 | 20144 | 60.8 |
| single_full | 43 | 8 | 8 | 0 | 0 | 0 | 28 | 24 | 224830 | 682.2 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 16 | -0.125 | [-0.375, +0.125] |
| 50_50 − single_full | 16 | -0.062 | [-0.188, +0.000] |
| 75_25 − 50_50 | 15 | -0.067 | [-0.200, +0.000] |
| 25_75 − 50_50 | 15 | +0.000 | [+0.000, +0.000] |
| 75_25 − 25_75 | 15 | -0.067 | [-0.200, +0.000] |
| mean_informative − single_full | 15 | -0.089 | [-0.244, +0.000] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
