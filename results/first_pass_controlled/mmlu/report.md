# mmlu controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 76 | 55 | 14 | 7 | 3 | 66566 |
| 50_50 | 76 | 52 | 12 | 12 | 4 | 64927 |
| 25_75 | 76 | 51 | 11 | 14 | 7 | 52436 |
| single_full | 76 | 52 | 12 | 12 | 4 | 81087 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 69 | 61 | 55 | 4 | 3 | 1 | 0 | 0 | 67263 | 208.3 |
| 50_50 | 69 | 58 | 52 | 4 | 6 | 4 | 3 | 4 | 83819 | 261.5 |
| 25_75 | 67 | 59 | 51 | 3 | 7 | 2 | 1 | 2 | 69151 | 213.3 |
| generic_50_50 | 73 | 62 | 52 | 3 | 7 | 0 | 2 | 2 | 78851 | 243.4 |
| single_full | 76 | 52 | 52 | 0 | 0 | 0 | 12 | 4 | 81087 | 249.8 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |
| 50_50 − generic_50_50 | 69 | -0.058 | [-0.145, +0.029] |
| 50_50 − single_full | 69 | +0.087 | [-0.014, +0.188] |
| 75_25 − 50_50 | 69 | +0.043 | [-0.029, +0.116] |
| 25_75 − 50_50 | 67 | +0.030 | [-0.030, +0.090] |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
