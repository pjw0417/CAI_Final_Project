# gsm8k controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 48 | 45 | 3 | 0 | 0 | 16354 |
| 50_50 | 48 | 45 | 3 | 0 | 0 | 14359 |
| 25_75 | 48 | 45 | 3 | 0 | 0 | 14359 |
| single_full | 48 | 45 | 3 | 0 | 0 | 14359 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 48 | 45 | 45 | 1 | 0 | 1 | 0 | 0 | 28097 | 86.0 |
| single_full | 48 | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 14359 | 43.8 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
