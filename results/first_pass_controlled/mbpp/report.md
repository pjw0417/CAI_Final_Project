# mbpp controlled experiment report

Completed calls only. Unscored answers count as unsuccessful attempts; pending informative revisions are excluded.

![Final accuracy by condition](accuracy.svg)


## Initial answers (before feedback)

| Condition | Tasks | Correct | Incorrect | Unscored | Limit hits | Generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 91 | 52 | 32 | 7 | 7 | 121955 |
| 50_50 | 91 | 54 | 28 | 9 | 10 | 105144 |
| 25_75 | 91 | 50 | 31 | 10 | 14 | 84162 |
| single_full | 91 | 55 | 30 | 6 | 6 | 135676 |

## Completed conditions

| Condition | Tasks | Final correct | Initial correct | Incorrect→correct | Unscored→correct | Correct→incorrect/unscored | Unscored final | Limit hits | Generated tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| generic_50_50 | 82 | 54 | 54 | 2 | 0 | 2 | 0 | 1 | 125153 | 378.2 |
| single_full | 91 | 55 | 55 | 0 | 0 | 0 | 6 | 6 | 135676 | 409.9 |

## Paired accuracy differences

First condition minus second, with 95% paired bootstrap confidence interval (10,000 samples):

| Comparison | Paired tasks | Difference | 95% CI |
| --- | ---: | ---: | ---: |

Token limits are ceilings; actual generated tokens can differ. Code-task correctness uses saved benchmark-test outcomes.
