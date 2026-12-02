# mmlu controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 76 | 55 | 14 | 7 | 3 | 66566 |
| 50_50 | 76 | 52 | 12 | 12 | 4 | 64927 |
| 25_75 | 76 | 51 | 11 | 14 | 7 | 52436 |
| single_full | 76 | 52 | 12 | 12 | 4 | 81087 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 76 | 61 | 80.3% | 73 | 3 | 0 | 0 |
| 50_50 | 76 | 59 | 77.6% | 73 | 3 | 0 | 0 |
| 25_75 | 76 | 60 | 78.9% | 70 | 6 | 0 | 0 |
| generic_50_50 | 76 | 62 | 81.6% | 73 | 0 | 0 | 3 |
| single_full | 76 | 52 | 68.4% | 76 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 73 | 61 | 55 | 4 | 3 | 1 | 0 | 0 | 71811 | 225.5 |
| 50_50 | 73 | 59 | 52 | 5 | 6 | 4 | 3 | 4 | 92448 | 295.6 |
| 25_75 | 70 | 60 | 51 | 4 | 7 | 2 | 1 | 2 | 74167 | 237.5 |
| generic_50_50 | 73 | 62 | 52 | 3 | 7 | 0 | 2 | 2 | 78851 | 243.4 |
| single_full | 76 | 52 | 52 | 0 | 0 | 0 | 12 | 4 | 81087 | 249.8 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 73 | -0.041 | [-0.123, +0.041] |
| 50_50 − single_full | 73 | +0.096 | [+0.000, +0.192] |
| 75_25 − 50_50 | 70 | +0.014 | [-0.057, +0.086] |
| 25_75 − 50_50 | 70 | +0.029 | [-0.029, +0.086] |
| 75_25 − 25_75 | 70 | -0.014 | [-0.100, +0.071] |
| mean_informative − single_full | 70 | +0.114 | [+0.029, +0.205] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
