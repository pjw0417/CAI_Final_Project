# MINT Feedback Experiments

## Goal and design

Test whether `openai/gpt-oss-20b` benefits from revising an answer after feedback under the same **8,192 generated-token allowance**. The allowance is a ceiling; actual token use can be lower. Paired conditions keep task IDs, model, temperature, and initial prompts fixed; revision instructions differ by feedback condition. MINT supplies tasks and references, and our runner applies its task scoring rules to extracted final answers.

## Experiment sequence

| Stage | Comparison | Question |
| --- | --- | --- |
| Pilot | Initial answer and optional generic review | How many tokens does the model use, and when does a review help or hurt? Pilot scores are provisional. |
| 1 | Informative feedback at 75/25, 50/50, and 25/75 initial/revision token splits | Which split gives the best final accuracy? |
| 2 | Informative feedback versus generic review, using the **same saved 50/50 initial answer** | Does an external error cue help beyond self-review? |
| 3 | Three-split informative mean versus one full-budget answer on common completed tasks; 50/50 comparison retained in per-set reports | Does revision outperform a single answer? |

The pilot is descriptive. Controlled comparisons use paired task IDs and report the number of completed pairs. An unresolved feedback row is excluded from an informative comparison when its revision is missing; the baseline result remains available. Report exclusions because reviewed cases may differ in difficulty from pending cases.

## Measures

- Initial and final accuracy, plus incorrect-to-correct repairs and correct-to-incorrect regressions.
- Actual prompt and generated tokens, limit hits, runtime, and responses with no scorable final text.
- Paired accuracy differences with 95% bootstrap confidence intervals in each task-set report.
- Cases where the answer changed, feedback did not help, or scoring and the reference need inspection.

## Implementation and results

`run_controlled.sbatch` runs MATH, GSM8K, TheoremQA, MMLU, HotpotQA, HumanEval, and MBPP. Set `TASK_SET` to one of `math`, `gsm8k`, `theoremqa`, `mmlu`, `hotpotqa`, `humaneval`, `mbpp`, or `all`. `TASK_COUNT=0` uses the full selected set. Results, feedback, audit files, and per-set reports live in `results/controlled/TASK_SET/`. The same batch script resumes saved calls on the second pass and adds informative revisions only where matching feedback is approved. It also saves generic 50/50 reviews and full-budget single answers.

The controlled batch script requests **one H100 GPU** with vLLM tensor parallel size 1, matching the saved first-pass hardware. The pilot script requests two H200 GPUs; it defaults to 100 MATH tasks and 6,144 tokens per call, writes under `results/pilot/`, and is not a fixed-budget comparison.

`mint_scoring.py` follows MINT task success rules: numeric tolerance or text matching for general reasoning, option matching for MMLU, answer-type rules for TheoremQA, and benchmark tests for code. The chat-answer extractor, safe arithmetic parsing for TheoremQA, and fenced-code extraction are project adapters. Code tests run in a timed child process on a trusted compute node. Inspect score-sensitive answers before final claims.

Use `python3 analyze.py task math` or `python3 analyze.py all` to regenerate controlled Markdown reports and SVG charts. The [combined report](results/controlled/all-report.md) includes paired comparisons, pooled outcome counts, and resource use by task set. Pooled counts are descriptive because task types differ. The original Experiment 3 plan specified 50/50 versus single answer, which remains in each task-set report. [commands.md](commands.md) has the PACE setup, copy, submission, review, and reporting commands. The original [proposal](docs/proposal.pdf) and [milestone](docs/milestone.pdf) are in `docs/`.

### First-pass feedback findings

| Set | Main issue to check when writing feedback |
| --- | --- |
| MATH | Truncated solutions and final answers expressed with units, equations, or LaTeX. |
| GSM8K | Quantity and timing assumptions; some questions admit more than one reading. |
| TheoremQA | Mixed answer types and references that may use an approximation or omit a needed input. |
| MMLU | Answers given as option text or numbers, plus questionable references. |
| HotpotQA | Missing final text, aliases and paraphrases, and wrong entity links. |
| HumanEval | Occasional incomplete code or unmet public function behavior. |
| MBPP | Incomplete programs, interface mismatches, and several underspecified or inconsistent references. |

The feedback is **reference-guided external feedback**. The tested model receives its saved answer and a cue, not the benchmark reference or hidden coding tests. Cues identify a verified error without giving the answer; verified correct responses use the standard neutral cue. Review `feedback.jsonl` together with `feedback-review-audit.jsonl`, matching both `task_id` and `initial_sha256`. Leave an uncertain case `reviewed: false`; the runner skips its informative revision. Four MBPP responses currently remain pending because their prompts or references do not support a defensible correction. Check the [readiness report](results/controlled/feedback-readiness.md) for the latest counts.

For team review, assign one task set per reviewer:

1. Read each pending response, its task and reference, and the audit evidence. Update the cue and classification only when the judgment is defensible.
2. Check existing specific cues for accuracy and answer leakage; spot-check neutral cues on scoring-sensitive tasks.
3. Run `python3 check_feedback_review.py --task-set TASK_SET`, then `python3 check_feedback_review.py` for the combined report. Exit status 1 means issues remain. A passing file check does not replace human judgment.

A full-coverage second pass requires all reviewable rows approved. A partial run is usable for a **clearly labeled paired-subset analysis** with the skipped cases reported. Calls without final response text cannot receive revision feedback.

### Reusable prompt for reference-guided informative feedback by GPT-6 Sol Light


```text
Review all seven MINT task sets under results/controlled/ and replace the
unreviewed feedback drafts with reference-guided, response-specific drafts.
Work through every unique (task_id, SHA-256 of exact initial content) in
75_25.jsonl, 50_50.jsonl, and 25_75.jsonl. Do not sample, infer from a
score alone, or reuse one cue across different responses without checking it.
Do not edit any experiment JSONL file.

For each response, read the full problem, reference, final response, and
available reasoning. Independently classify it as correct, incorrect with a
located error, incorrect with no located error, unscorable, or reference/
evaluator issue. Check answer equivalence before labeling an error:
- Math/GSM8K: fractions, units, percentages, symbolic expressions, and
  rounding. Recalculate when the reference appears inconsistent.
- MMLU: map an answer value or explanation to the option text; do not require
  only a letter.
- HotpotQA: recognize paraphrases, aliases, yes/no sentences, and entity
  names; exact string mismatch alone is not an error.
- TheoremQA: inspect answer types and independently verify suspect numeric
  references.
- HumanEval/MBPP: inspect code and test failures. Describe the unmet behavior
  in the public task specification without revealing test inputs or outputs.

Feedback rules:
1. For a response independently judged incorrect with a located error, write
   one short, actionable cue pointing to the particular assumption, step,
   entity link, operation, or behavior that needs rechecking. Do not state the
   correct answer, an equivalent value, an option letter, a full solution, or
   hidden test details. A generic instruction to review is not informative.
2. For a response independently judged correct, use exactly:
   "No specific error was identified. Verify your reasoning and final answer."
3. If the answer is wrong but the error cannot be located, or if scoring or
   the reference is uncertain, mark it pending human adjudication. Do not
   disguise it as a study-ready neutral or invent an error.
4. Skip calls with no final response text. Apply the same rules to every split
   without mentioning split, token limit, saved grade, or reference in feedback.

Write one row per unique response to each task set's feedback.jsonl with
task_id, initial_sha256, reviewed=false, and feedback. Put classification,
brief evidence, and any concern in a separate per-set audit file. Pending
rows may have a placeholder cue but must remain reviewed=false. Never set
reviewed=true automatically or overwrite already human-reviewed rows.

Validate every hash against exact saved content, detect duplicate keys, and
check each cue for answer leakage. Report per set: total unique responses,
no-final-text calls, correct, specific-error cues, incorrect but unresolved,
unscorable, reference/evaluator concerns, and neutral cues. List every
questionable reference and every case still requiring a human decision.
Do not claim the informative condition is ready while wrong answers remain
without defensible specific cues or unresolved cases are marked reviewed.
```
