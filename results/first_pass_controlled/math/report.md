# math controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 100 | 86 | 5 | 9 | 8 | 180029 |
| 50_50 | 100 | 86 | 4 | 10 | 9 | 153823 |
| 25_75 | 100 | 71 | 3 | 26 | 25 | 119891 |
| single_full | 100 | 90 | 5 | 5 | 4 | 179181 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 93 | 90 | 86 | 1 | 3 | 0 | 0 | 2 | 170161 | 1182.7 |
| single_full | 100 | 90 | 90 | 0 | 0 | 0 | 5 | 4 | 179181 | 1254.2 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
