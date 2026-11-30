# hotpotqa controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 43 | 7 | 7 | 29 | 24 | 175634 |
| 50_50 | 43 | 6 | 5 | 32 | 27 | 122738 |
| 25_75 | 43 | 6 | 4 | 33 | 28 | 65788 |
| single_full | 43 | 8 | 7 | 28 | 24 | 224830 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 16 | 8 | 6 | 0 | 3 | 1 | 1 | 0 | 20144 | 60.8 |
| single_full | 43 | 8 | 8 | 0 | 0 | 0 | 28 | 24 | 224830 | 682.2 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
