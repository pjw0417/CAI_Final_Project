# MINT controlled results across task sets

Seven MINT task sets, one model run per condition, with an 8,192-token generation ceiling. Split comparisons use the same tasks completed under all three splits. Informative versus generic uses matched 50/50 tasks; the three-split mean versus single uses tasks completed under all three informative splits and the single answer. Differences are percentage points (pp); intervals are 95% paired bootstrap intervals from 10,000 resamples. Positive values favor the first condition. See each task set's `report.md` for counts and initial-to-final transitions.

![Matched-task accuracy differences with confidence intervals](all-paired.svg)

**How to read a 95% paired bootstrap interval:** Take MMLU's three-split mean versus single answer: +11.4 percentage points (pp), interval +2.9 to +20.5 pp. For each matched task, we subtract its single-answer outcome from its mean outcome across the three splits. We then draw matched tasks *with replacement* 10,000 times and recalculate the average difference. The interval spans the middle 95% of those recalculated differences. Resampling whole tasks keeps the two strategies paired on the same questions. The interval describes how sensitive the estimate is to which tasks are sampled; it is not a 95% probability that a fixed, unknown effect lies in that range. An interval crossing zero does not clearly favor either condition in these data. These intervals do not account for grader uncertainty or multiple comparisons.

**Study scope:** The tables below cover the planned accuracy, repair, regression, token-use, runtime, and limit-hit measures for this run. The original proposal also proposed multiple token allowances, repeated runs, and up to three feedback rounds; those were not run. The milestone narrowed the immediate experiment to one allowance and one revision round. Results therefore do not measure variation between independent runs or effects of additional feedback rounds.

## RQ1. Which initial/revision token split performs best?

**Answer:** No split consistently wins. All three pairwise comparisons below use the same completed tasks within each set, and every interval includes zero. The 25/75 split completed the fewest revisions; the all-task success table below exposes this loss of coverage. Thus the data do not establish an optimal split.

| Task set | Common tasks | 75/25 − 50/50 (pp; 95% CI) | 25/75 − 50/50 (pp; 95% CI) | 75/25 − 25/75 (pp; 95% CI) |
| --- | ---: | --- | --- | --- |
| Math | 76 | 0.0 (−3.9 to +3.9) | 0.0 (0.0 to 0.0) | 0.0 (−3.9 to +3.9) |
| GSM8K | 48 | 0.0 (−6.2 to +6.2) | 0.0 (0.0 to 0.0) | 0.0 (−6.2 to +6.2) |
| TheoremQA | 29 | −3.4 (−10.3 to 0.0) | 0.0 (0.0 to 0.0) | −3.4 (−10.3 to 0.0) |
| MMLU | 70 | +1.4 (−5.7 to +8.6) | +2.9 (−2.9 to +8.6) | −1.4 (−10.0 to +7.1) |
| HotpotQA | 15 | −6.7 (−20.0 to 0.0) | 0.0 (0.0 to 0.0) | −6.7 (−20.0 to 0.0) |
| HumanEval | 42 | −2.4 (−9.5 to +4.8) | +2.4 (0.0 to +7.1) | −4.8 (−11.9 to 0.0) |
| MBPP | 76 | +3.9 (−1.3 to +10.5) | +1.3 (0.0 to +3.9) | +2.6 (−2.6 to +7.9) |

Across the seven sets, completed informative revisions number 396 for 75/25, 388 for 50/50, and 360 for 25/75, out of 452 tasks per condition. A split that fails to produce a final initial response cannot receive feedback under this protocol.

## RQ2. Does informative feedback improve on generic self-review?

**Answer:** It clearly helps MBPP in these runs: +20.5 pp on 78 matched tasks, with the interval above zero. The other six task sets show no similarly clear gain; Math, MMLU, and HotpotQA have negative point estimates. The generic and informative 50/50 conditions reuse the same initial responses, so this comparison isolates the revision message on the matched tasks.

| Task set | Matched tasks | Informative − generic (pp) | 95% CI (pp) |
| --- | ---: | ---: | ---: |
| Math | 93 | −3.2 | −7.5 to 0.0 |
| GSM8K | 48 | +4.2 | −4.2 to +12.5 |
| TheoremQA | 38 | +2.6 | 0.0 to +7.9 |
| MMLU | 73 | −4.1 | −12.3 to +4.1 |
| HotpotQA | 16 | −12.5 | −37.5 to +12.5 |
| HumanEval | 42 | 0.0 | −7.1 to +7.1 |
| MBPP | 78 | +20.5 | +10.3 to +30.8 |

For MBPP's 50/50 informative condition, 17 initially incorrect responses became correct and one initially correct response became incorrect. This is the strongest observed evidence that a specific cue can help revision.

## RQ3. Does informative revision across the three splits beat one full-budget answer?

**Answer:** On the common completed tasks, the mean of the three informative split outcomes exceeds the single-answer outcome for MBPP (+22.8 pp) and MMLU (+11.4 pp), with intervals above zero. The other five intervals touch or cross zero. This is an average success rate across split choices for each task, not a combined answer or a majority vote.

| Task set | Matched tasks | Three-split mean − single (pp) | 95% CI (pp) |
| --- | ---: | ---: | ---: |
| Math | 76 | +1.3 | −0.9 to +4.4 |
| GSM8K | 48 | +4.2 | 0.0 to +9.7 |
| TheoremQA | 29 | +2.3 | −3.4 to +10.3 |
| MMLU | 70 | +11.4 | +2.9 to +20.5 |
| HotpotQA | 15 | −8.9 | −24.4 to 0.0 |
| HumanEval | 42 | +2.4 | −2.4 to +8.7 |
| MBPP | 76 | +22.8 | +14.0 to +32.5 |

**Interpretation limits:** These are single runs with many comparisons and no multiple-comparison adjustment. HotpotQA's three-split comparison covers only 15 of 43 tasks because many initial responses had no final text; its matched result should not be read as a full-set estimate. Four MBPP responses still lack approved feedback. The all-task measure provisionally counts their missing revisions as unsuccessful; matched comparisons exclude them. Accuracy follows the project's MINT-style scoring, including saved code benchmark tests, and can still be affected by ambiguous references or answer formats. Token allocations are ceilings, not guaranteed token use.

## All-task success by condition

Every condition in a task set uses the same assigned-task denominator. Missing revisions count as unsuccessful; the completed count shows coverage. Paired comparisons above use matching completed task IDs.

![All-task success by task set and condition](all-accuracy.svg)

| Task set | Condition | Assigned | Completed | Correct | All-task success |
| --- | --- | ---: | ---: | ---: | ---: |
| math | 75_25 | 100 | 94 | 86 | 86.0% |
| math | 50_50 | 100 | 93 | 87 | 87.0% |
| math | 25_75 | 100 | 78 | 75 | 75.0% |
| math | generic_50_50 | 100 | 93 | 90 | 90.0% |
| math | single_full | 100 | 100 | 90 | 90.0% |
| gsm8k | 75_25 | 48 | 48 | 47 | 97.9% |
| gsm8k | 50_50 | 48 | 48 | 47 | 97.9% |
| gsm8k | 25_75 | 48 | 48 | 47 | 97.9% |
| gsm8k | generic_50_50 | 48 | 48 | 45 | 93.8% |
| gsm8k | single_full | 48 | 48 | 45 | 93.8% |
| theoremqa | 75_25 | 49 | 38 | 25 | 51.0% |
| theoremqa | 50_50 | 49 | 38 | 28 | 57.1% |
| theoremqa | 25_75 | 49 | 30 | 24 | 49.0% |
| theoremqa | generic_50_50 | 49 | 38 | 27 | 55.1% |
| theoremqa | single_full | 49 | 49 | 29 | 59.2% |
| mmlu | 75_25 | 76 | 73 | 61 | 80.3% |
| mmlu | 50_50 | 76 | 73 | 59 | 77.6% |
| mmlu | 25_75 | 76 | 70 | 60 | 78.9% |
| mmlu | generic_50_50 | 76 | 73 | 62 | 81.6% |
| mmlu | single_full | 76 | 76 | 52 | 68.4% |
| hotpotqa | 75_25 | 43 | 19 | 6 | 14.0% |
| hotpotqa | 50_50 | 43 | 16 | 6 | 14.0% |
| hotpotqa | 25_75 | 43 | 15 | 6 | 14.0% |
| hotpotqa | generic_50_50 | 43 | 16 | 8 | 18.6% |
| hotpotqa | single_full | 43 | 43 | 8 | 18.6% |
| humaneval | 75_25 | 45 | 44 | 41 | 91.1% |
| humaneval | 50_50 | 45 | 42 | 41 | 91.1% |
| humaneval | 25_75 | 45 | 42 | 42 | 93.3% |
| humaneval | generic_50_50 | 45 | 42 | 41 | 91.1% |
| humaneval | single_full | 45 | 45 | 41 | 91.1% |
| mbpp | 75_25 | 91 | 80 | 75 | 82.4% |
| mbpp | 50_50 | 91 | 78 | 70 | 76.9% |
| mbpp | 25_75 | 91 | 77 | 70 | 76.9% |
| mbpp | generic_50_50 | 91 | 82 | 54 | 59.3% |
| mbpp | single_full | 91 | 91 | 55 | 60.4% |

## Outcome and compute summary

Pooled counts across task sets are descriptive because task types and sizes differ. In the chart, each repair or regression rate uses the eligible initial answers among completed revisions as its denominator: initially incorrect, unscored, or correct, respectively. Repairs, regressions, and answer changes count completed revisions only; missing revisions are included in assigned and initial-correct counts. An unscored final call is distinct from a missing revision.

![Repairs and regressions by condition](all-transitions.svg)

| Condition | Assigned | Completed | Initial correct | Final correct | Incorrect→correct | Unscored→correct | Correct→wrong/unscored | Wrong→still wrong | Answer changed | Unscored final | No initial final text | Awaiting feedback | No saved condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75_25 | 452 | 396 | 312 | 341 | 32 | 7 | 10 | 35 | 130 | 17 | 52 | 4 | 0 |
| 50_50 | 452 | 388 | 310 | 338 | 26 | 10 | 8 | 33 | 116 | 10 | 60 | 4 | 0 |
| 25_75 | 452 | 360 | 285 | 324 | 29 | 12 | 2 | 27 | 108 | 5 | 88 | 4 | 0 |
| generic_50_50 | 452 | 392 | 310 | 327 | 9 | 14 | 6 | 54 | 95 | 6 | 0 | 0 | 60 |
| single_full | 452 | 452 | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 64 | 0 | 0 | 0 |

## Resource use by task set

Each row sums all saved calls for that task set and condition, including initial calls without a revision. Per-task averages divide by assigned tasks within that set; missing revisions therefore lower them. Compare averages with the completed count. These resource figures are descriptive; a strict efficiency comparison would use the same task IDs in both conditions. Seconds are recorded inference-call time, not full Slurm job time. Limit hits count calls. Generic 50/50 reuses saved initial calls, so condition rows must not be summed as unique GPU work.

| Task set | Condition | Assigned | Completed | Prompt tokens | Generated tokens | Generated / assigned task | Inference seconds | Seconds / assigned task | Limit hits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| math | 75_25 | 100 | 94 | 62,795 | 230,172 | 2,301.7 | 1,402.7 | 14.0 | 13 |
| math | 50_50 | 100 | 93 | 59,762 | 203,737 | 2,037.4 | 1,225.5 | 12.3 | 11 |
| math | 25_75 | 100 | 78 | 51,181 | 152,670 | 1,526.7 | 939.7 | 9.4 | 25 |
| math | generic_50_50 | 100 | 93 | 57,764 | 170,161 | 1,701.6 | 1,182.7 | 11.8 | 2 |
| math | single_full | 100 | 100 | 16,146 | 179,181 | 1,791.8 | 1,254.2 | 12.5 | 4 |
| gsm8k | 75_25 | 48 | 48 | 16,435 | 29,172 | 607.8 | 91.7 | 1.9 | 1 |
| gsm8k | 50_50 | 48 | 48 | 16,429 | 27,299 | 568.7 | 84.9 | 1.8 | 0 |
| gsm8k | 25_75 | 48 | 48 | 16,429 | 26,813 | 558.6 | 83.2 | 1.7 | 0 |
| gsm8k | generic_50_50 | 48 | 48 | 16,643 | 28,097 | 585.4 | 86.0 | 1.8 | 0 |
| gsm8k | single_full | 48 | 48 | 7,189 | 14,359 | 299.1 | 43.8 | 0.9 | 0 |
| theoremqa | 75_25 | 49 | 38 | 16,730 | 155,233 | 3,168.0 | 474.4 | 9.7 | 16 |
| theoremqa | 50_50 | 49 | 38 | 16,402 | 119,783 | 2,444.6 | 364.4 | 7.4 | 11 |
| theoremqa | 25_75 | 49 | 30 | 14,636 | 73,705 | 1,504.2 | 223.8 | 4.6 | 19 |
| theoremqa | generic_50_50 | 49 | 38 | 15,085 | 79,765 | 1,627.9 | 244.4 | 5.0 | 2 |
| theoremqa | single_full | 49 | 49 | 7,215 | 128,573 | 2,623.9 | 393.3 | 8.0 | 9 |
| mmlu | 75_25 | 76 | 73 | 35,861 | 90,243 | 1,187.4 | 282.4 | 3.7 | 3 |
| mmlu | 50_50 | 76 | 73 | 39,877 | 104,736 | 1,378.1 | 333.4 | 4.4 | 7 |
| mmlu | 25_75 | 76 | 70 | 36,965 | 86,455 | 1,137.6 | 274.8 | 3.6 | 8 |
| mmlu | generic_50_50 | 76 | 73 | 39,696 | 78,851 | 1,037.5 | 243.4 | 3.2 | 2 |
| mmlu | single_full | 76 | 76 | 11,513 | 81,087 | 1,066.9 | 249.8 | 3.3 | 4 |
| hotpotqa | 75_25 | 43 | 19 | 8,077 | 185,272 | 4,308.7 | 563.2 | 13.1 | 25 |
| hotpotqa | 50_50 | 43 | 16 | 7,635 | 128,020 | 2,977.2 | 387.8 | 9.0 | 27 |
| hotpotqa | 25_75 | 43 | 15 | 7,478 | 70,805 | 1,646.6 | 214.3 | 5.0 | 28 |
| hotpotqa | generic_50_50 | 43 | 16 | 4,897 | 20,144 | 468.5 | 60.8 | 1.4 | 0 |
| hotpotqa | single_full | 43 | 43 | 4,435 | 224,830 | 5,228.6 | 682.2 | 15.9 | 24 |
| humaneval | 75_25 | 45 | 44 | 31,590 | 55,312 | 1,229.2 | 170.2 | 3.8 | 1 |
| humaneval | 50_50 | 45 | 42 | 29,920 | 56,720 | 1,260.4 | 174.0 | 3.9 | 4 |
| humaneval | 25_75 | 45 | 42 | 29,708 | 50,193 | 1,115.4 | 153.8 | 3.4 | 4 |
| humaneval | generic_50_50 | 45 | 42 | 29,506 | 53,497 | 1,188.8 | 161.7 | 3.6 | 1 |
| humaneval | single_full | 45 | 45 | 10,194 | 46,189 | 1,026.4 | 139.7 | 3.1 | 2 |
| mbpp | 75_25 | 91 | 80 | 40,924 | 154,067 | 1,693.0 | 469.5 | 5.2 | 7 |
| mbpp | 50_50 | 91 | 78 | 39,725 | 141,537 | 1,555.4 | 428.0 | 4.7 | 10 |
| mbpp | 25_75 | 91 | 77 | 38,746 | 120,248 | 1,321.4 | 363.7 | 4.0 | 14 |
| mbpp | generic_50_50 | 91 | 82 | 40,124 | 125,153 | 1,375.3 | 378.2 | 4.2 | 1 |
| mbpp | single_full | 91 | 91 | 11,680 | 135,676 | 1,490.9 | 409.9 | 4.5 | 6 |
