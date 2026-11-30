# theoremqa controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 49 | 27 | 6 | 16 | 11 | 125350 |
| 50_50 | 49 | 27 | 9 | 13 | 11 | 88488 |
| 25_75 | 49 | 23 | 5 | 21 | 19 | 60273 |
| single_full | 49 | 29 | 9 | 11 | 9 | 128573 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 38 | 27 | 27 | 0 | 1 | 1 | 2 | 2 | 79765 | 244.4 |
| single_full | 49 | 29 | 29 | 0 | 0 | 0 | 11 | 9 | 128573 | 393.3 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
