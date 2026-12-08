# MINT Feedback Experiments

This project tests whether `openai/gpt-oss-20b` benefits from revising an answer under a fixed **8,192 generated-token ceiling**. The ceiling is shared between the initial answer and one revision; actual token use can be lower. We evaluate seven [MINT task sets](https://github.com/xingyaoww/mint-bench): MATH, GSM8K, TheoremQA, MMLU, HotpotQA, HumanEval, and MBPP.

## Experiment workflow

1. **Pilot:** Run MATH tasks with different per-call token limits and an optional generic review. The pilot is exploratory, not a fixed-budget comparison.
2. **First controlled run:** Save initial answers for 75/25, 50/50, and 25/75 initial/revision token splits. Also run a generic review of the saved 50/50 answer and a single answer with the full allowance.
3. **Feedback preparation:** GPT-6 Sol Light drafts reference-guided, response-specific cues using the [feedback prompt](prompt.md). Human reviewers check the task, reference, response, and scoring evidence before approving each cue. Correct answers receive a neutral cue; error cues identify a problem without giving away the answer or hidden code tests.
4. **Second controlled run:** Resume saved records and run informative revisions only when approved feedback matches the task ID and SHA-256 hash of the exact initial response. Calls with no final response text cannot be revised; unresolved feedback remains pending.

The tested model receives its initial answer and approved cue, not the benchmark reference. Temperature is zero in the controlled runs. `mint_scoring.py` applies the project's MINT-based scoring to extracted final answers, including benchmark tests for code.

## Research questions and findings

- **RQ1 / H1 — Does one initial/revision token split consistently perform best?** H1 was not supported: no split consistently won on matched completed tasks. Of 452 assigned tasks per split, 396 reached informative revision at 75/25, 388 at 50/50, and 360 at 25/75. Giving the initial answer only 25% of the ceiling more often left no final text to revise.
- **RQ2 / H2 — Does informative feedback beat generic self-review?** H2 was partially supported: informative feedback improved MBPP accuracy by 20.5 percentage points on 78 matched 50/50 tasks (95% paired bootstrap interval: +10.3 to +30.8); MATH, GSM8K, TheoremQA, MMLU, HotpotQA, and HumanEval showed no similarly clear gain. Specific cues may help locate unmet behavior in MBPP code. The model may already be familiar with widely used MATH and GSM8K problems, and their high accuracy leaves less room to improve. For TheoremQA's concept questions and HotpotQA's fact-linking questions, it may be hard to give a useful cue without revealing the answer. These possibilities do not explain every result and were not tested directly.
- **RQ3 / H3 — Does informative revision beat one full-budget answer?** H3 was partially supported: the mean across three informative splits exceeded a single answer on matched MBPP tasks by 22.8 points and MMLU tasks by 11.4 points. MATH, GSM8K, TheoremQA, HotpotQA, and HumanEval showed no clear advantage. A specific cue may help the model repair code that misses a required MBPP behavior; MBPP also had more room to improve than HumanEval, whose single-answer success was already 91.1%. On multiple-choice MMLU questions, an error cue may prompt the model to reconsider a small set of alternatives, although we did not test whether it did so. The three-split mean averages separate outcomes, not a combined answer.

These interpretations are hypotheses about the observed patterns, not established mechanisms.

## Limitations and future work

Results come from one run per condition, one model, one 8,192-token ceiling, and one revision round. Matched comparisons exclude missing revisions, which may select easier tasks; all-task summaries count them as unsuccessful. Only 15 of 43 HotpotQA tasks entered the three-split comparison, and four MBPP responses lacked approved feedback. Answer extraction, ambiguous references, benchmark scoring, and multiple comparisons also limit conclusions about small differences.

Future experiments should vary token ceilings, models, and feedback rules; repeat runs; and test several feedback rounds and longer interactions. Creative and cooperative real-world tasks would also show whether revision helps when quality cannot be reduced to a correct/incorrect benchmark score.

## Files and reproduction

- [Combined results](results/controlled/all-report.md): per-set accuracy, paired differences and confidence intervals, repairs and regressions, resource use, and graphs. Each `results/controlled/TASK_SET/` folder has a task-set report and saved JSONL records.
- [Commands](commands.md): PACE setup, submissions, feedback review, second pass, and report generation.
- [Feedback-drafting prompt](prompt.md): instructions used for GPT-6 Sol Light drafts. `feedback.jsonl` and `feedback-review-audit.jsonl` store cues and human review decisions; [feedback readiness](results/controlled/feedback-readiness.md) records unresolved cases.
- `run_pilot.sbatch`, `pilot_math.py`: exploratory MATH pilot. `run_controlled.sbatch`, `controlled_experiments.py`: resumable controlled runs. `check_feedback_review.py`: feedback consistency checks. `analyze.py`, `report_charts.py`: reports and charts.

Run `python3 analyze.py all` to regenerate the combined report, or `python3 analyze.py task math` for one task set. The original [proposal](docs/proposal.pdf) and [milestone](docs/milestone.pdf) are in `docs/`.
