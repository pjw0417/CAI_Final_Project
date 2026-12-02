# gsm8k controlled experiment report

All-task success counts a missing or unscored final answer as unsuccessful. Pending feedback is reported separately. Paired differences below use only task IDs with both completed conditions.

![All-task success by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 48 | 45 | 3 | 0 | 0 | 16354 |
| 50_50 | 48 | 45 | 3 | 0 | 0 | 14359 |
| 25_75 | 48 | 45 | 3 | 0 | 0 | 14359 |
| single_full | 48 | 45 | 3 | 0 | 0 | 14359 |

## All-task success

All conditions use the same assigned-task denominator. A missing revision is unsuccessful for this end-to-end measure; pending feedback is shown separately because it can still change the result.

| Condition | Assigned | Final correct | Success | Completed | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 48 | 47 | 97.9% | 48 | 0 | 0 | 0 |
| 50_50 | 48 | 47 | 97.9% | 48 | 0 | 0 | 0 |
| 25_75 | 48 | 47 | 97.9% | 48 | 0 | 0 | 0 |
| generic_50_50 | 48 | 45 | 93.8% | 48 | 0 | 0 | 0 |
| single_full | 48 | 45 | 93.8% | 48 | 0 | 0 | 0 |

## Completed revisions and transitions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 48 | 47 | 45 | 2 | 0 | 0 | 1 | 1 | 29172 | 91.7 |
| 50_50 | 48 | 47 | 45 | 2 | 0 | 0 | 0 | 0 | 27299 | 84.9 |
| 25_75 | 48 | 47 | 45 | 2 | 0 | 0 | 0 | 0 | 26813 | 83.2 |
| generic_50_50 | 48 | 45 | 45 | 1 | 0 | 1 | 0 | 0 | 28097 | 86.0 |
| single_full | 48 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 14359 | 43.8 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples). Split comparisons use the same tasks completed under all three splits:

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 48 | +0.042 | [-0.042, +0.125] |
| 50_50 − single_full | 48 | +0.042 | [+0.000, +0.104] |
| 75_25 − 50_50 | 48 | +0.000 | [-0.062, +0.062] |
| 25_75 − 50_50 | 48 | +0.000 | [+0.000, +0.000] |
| 75_25 − 25_75 | 48 | +0.000 | [-0.062, +0.062] |
| mean_informative − single_full | 48 | +0.042 | [+0.000, +0.097] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
