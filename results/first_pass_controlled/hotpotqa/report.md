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
| 75_25 | 19 | 6 | 7 | 0 | 0 | 1 | 6 | 1 | 37816 | 116.4 |
| 50_50 | 16 | 6 | 6 | 0 | 0 | 0 | 4 | 0 | 17428 | 53.4 |
| 25_75 | 15 | 6 | 6 | 0 | 0 | 0 | 4 | 0 | 13461 | 41.5 |
| generic_50_50 | 16 | 8 | 6 | 0 | 3 | 1 | 1 | 0 | 20144 | 60.8 |
| single_full | 43 | 8 | 8 | 0 | 0 | 0 | 28 | 24 | 224830 | 682.2 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 16 | -0.125 | [-0.375, +0.125] |
| 50_50 − single_full | 16 | -0.062 | [-0.188, +0.000] |
| 75_25 − 50_50 | 16 | -0.062 | [-0.188, +0.000] |
| 25_75 − 50_50 | 15 | +0.000 | [+0.000, +0.000] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
