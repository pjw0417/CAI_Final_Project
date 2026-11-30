# humaneval controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 45 | 40 | 4 | 1 | 1 | 32897 |
| 50_50 | 45 | 40 | 2 | 3 | 3 | 35153 |
| 25_75 | 45 | 39 | 3 | 3 | 4 | 28790 |
| single_full | 45 | 41 | 2 | 2 | 2 | 46189 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 42 | 41 | 40 | 2 | 0 | 1 | 1 | 1 | 53497 | 161.7 |
| single_full | 45 | 41 | 41 | 0 | 0 | 0 | 2 | 2 | 46189 | 139.7 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
