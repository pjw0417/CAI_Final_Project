# Project Experiment Plan

## Goal

Test whether `gpt-oss-20b` solves more problems when a fixed generation-token allowance is split between an initial answer and a revision after feedback. Use the same problems and total allowance for every condition.

## How we will use MINT

MINT will provide the problems and reference answers. We will start with its math subset, then consider coding tasks for the full project. We will **not modify MINT's core evaluation loop** for the first experiment. Instead, we will keep the cloned repository as a benchmark source and write our own small runner for the exact two-call sequence and token splits in the proposal. We will reuse or adapt its answer checker after auditing it; any scoring changes will live in our code and be documented. This keeps our results reproducible and avoids mixing tool use or extra turns into the fixed-budget comparison.

## Experiment sequence

The natural-behavior pilot comes first. The proposal then has **three controlled experiments**:

| Stage | Comparison | Main question |
| --- | --- | --- |
| Pilot | No feedback, then optional generic review on a small task set | How long does the model naturally reason, when does it stop, and what kinds of mistakes can revision fix? |
| Experiment 1 | Informative feedback with 75/25, 50/50, and 25/75 initial/revision token splits | Which allocation gives the highest final accuracy at the same total allowance? |
| Experiment 2 | Informative feedback vs. generic review, both starting from the **same saved 50/50 initial answers** | Does external error information help beyond asking the model to check itself? |
| Experiment 3 | 50/50 informative-feedback revision vs. one answer using the full allowance | Is feedback-guided revision better than spending the allowance on one answer? |

For the milestone, use about 20–30 paired MINT math problems and one total allowance chosen from the pilot. For the full project, repeat at multiple allowances and with multiple runs. Add coding problems and up to three feedback rounds only after the two-call design is working and its extra costs can be measured.

## What we will measure

- **Accuracy:** correctness of the first answer and final answer in each condition.
- **Repair and regression:** counts of incorrect-to-correct and correct-to-incorrect changes after revision.
- **Compute:** assigned token limits, actual generated tokens (including reasoning), prompt tokens, runtime, and whether output stopped naturally or hit a limit.
- **Behavior:** whether the model changes its answer, uses the feedback, repeats an error, or produces no scorable final answer.
- **Comparison uncertainty:** paired accuracy differences with 95% paired bootstrap confidence intervals for the full study. Keep per-task results so every comparison uses the same problems.

## Steps

1. **Set up the model on PACE ICE.** Use the shared Hugging Face cache at `/storage/ice1/0/4/lheck6/CS6604_ECE6256/hf_cache`. Confirm the `gpt-oss-20b` checkpoint is present, start vLLM on an allocated GPU node, and save the model and vLLM versions.
2. **Prepare MINT math tasks.** Start with 20–30 problems from `mint-bench/data/processed/math/test_prompts.json`. Keep a fixed list of problem IDs. Use MINT’s reference answers, but audit its answer checker: it accepts numeric answers within 5% of the reference.
3. **Observe natural behavior.** Run each problem once without feedback and with a generous output limit. Record the initial answer, actual generated tokens, whether the model stopped naturally or hit the limit, and correctness. On the same problems, try a generic “review your answer” turn. Inspect several full trajectories to see when revision helps or hurts.
4. **Check the feedback.** For incorrect initial answers, prepare informative feedback that identifies an error without giving away the answer. Manually review a sample for accuracy and answer leakage. Save feedback so the experiment can reuse it.
5. **Run the first controlled comparison.** Choose one total token allowance based on Step 3. Run 75/25, 50/50, and 25/75 initial/revision splits, plus a single-answer baseline with the full allowance. Use the same task IDs and generation settings. Compare informative feedback with generic review using identical saved 50/50 initial answers.
6. **Analyze paired results.** Report initial and final accuracy, actual generated tokens, runtime, incorrect-to-correct repairs, and correct-to-incorrect regressions. Show per-problem paired differences and inspect cases where the conditions disagree.
7. **Expand only after the pilot works.** Add more token allowances, repeated runs, coding tasks, and additional feedback rounds for the full project.

## Files we will need

- **Task selection/configuration:** fixed MINT problem IDs, model and endpoint settings, total allowances, token splits, seeds, and prompts.
- **Model serving instructions or job script:** how to start vLLM on an allocated PACE ICE GPU node using the shared cache.
- **Experiment runner:** sends the initial and revision requests, applies each token limit, and saves full responses plus usage metadata.
- **Feedback generator and review file:** creates and stores informative feedback for each relevant initial answer; records manual checks for errors or answer leakage.
- **Answer extraction and scoring:** converts model replies to final answers and checks them against MINT references using a documented rule.
- **Results and analysis:** machine-readable per-call and per-task records, a script that computes metrics and paired comparisons, and milestone tables or plots. Generated outputs should be kept separate from source code.

## Implementation notes

- MINT’s standard loop includes tool use and variable interaction steps, which would mix other effects into this comparison.
- A token limit is a ceiling, not guaranteed token use. Log actual completion tokens, including reasoning tokens, and whether a response was cut off. Keep any continuation or budget-forcing rule identical across conditions.
- Keep prompts, decoding settings, task IDs, feedback source, and answer extraction rules fixed across paired conditions. Save raw responses and metadata for every call.
- The first milestone is a feasibility result on a small paired math subset, not a claim about all MINT tasks or models.

## Natural-behavior pilot

`run_pilot.sbatch` runs the first 100 MINT MATH problems by default through `pilot_math.py`. The Python script itself defaults to 20 tasks when run directly. It writes one JSON record per problem with both raw responses, reasoning text when exposed, finish reasons, token usage, runtime, extracted answers, and provisional correctness. It extracts answers from `<answer>...</answer>` or complete `\boxed{...}` expressions in final response text. The pilot uses generic review only.

On PACE ICE, submit `sbatch run_pilot.sbatch` from this repository. The job uses the shared offline cache and the `CAI_A4` environment from the previous assignment, serves `openai/gpt-oss-20b` with a 16,384-token context limit, and writes output under `results/pilot/`. Its default output limit is 6,144 tokens per call. To change the pilot size or output limit, submit `sbatch --export=ALL,PILOT_COUNT=30,MAX_TOKENS=4096 run_pilot.sbatch`.

The pilot's exact numeric scorer is deliberately provisional. A response with no complete tagged or boxed final answer, or a nonnumeric answer, receives `null` correctness for manual review. Before reporting accuracy, audit answer extraction and scoring against the selected MINT tasks. The initial and review calls each have their own `MAX_TOKENS` ceiling, so this pilot is for observing behavior, not a fixed-total-budget comparison.

### What we expect to learn from the pilot

The pilot should tell us whether the model produces a scorable final answer reliably, how many tokens it actually uses before stopping, and how often the 6,144-token ceiling cuts it off. We will inspect whether a generic review repairs wrong answers, changes correct answers to wrong ones, or simply repeats the first answer. These observations help choose a useful total allowance, task subset, and answer-extraction rule for the controlled experiments. We are **not** expecting the pilot to establish that feedback improves accuracy: it uses no informative external feedback and does not hold total token use equal between one answer and two turns.

The pilot results and report are in `results/pilot/`. Run `python3 analyze.py pilot` to regenerate the report. No Apptainer build is needed.

## Controlled experiments across MINT task sets

`run_controlled.sbatch` accepts `TASK_SET=math`, `gsm8k`, `theoremqa`, `mmlu`, `hotpotqa`, `humaneval`, `mbpp`, or `all`. `TASK_COUNT=0` (the default) means every task in the selected set. Each set writes to `results/first_pass_controlled/TASK_SET/`, so overlapping task IDs stay separate. Examples:

The current batch scripts request two H200 GPUs on one node and use tensor parallel size 2. Earlier saved first-pass calls were generated on H100; document this hardware difference if later revisions resume those calls.

```bash
sbatch --export=ALL,TASK_SET=math run_controlled.sbatch
sbatch --export=ALL,TASK_SET=gsm8k run_controlled.sbatch
sbatch --export=ALL,TASK_SET=all run_controlled.sbatch
```

The runner saves 75/25, 50/50, and 25/75 initial answers, a generic review of the exact saved 50/50 initial answer, and a full-budget single-answer baseline. The default total allowance is 8,192 generated tokens. It resumes from existing JSONL snapshots, provided the task set, model, temperature, and allowance match. Each task-set folder contains its own `feedback.jsonl` for reviewed external feedback. After the first pass, the runner prints missing feedback hashes. Add rows like:

```json
{"task_id": 0, "initial_sha256": "SHA256_OF_INITIAL_CONTENT", "reviewed": true, "feedback": "Check the boundary-case count; one case is omitted."}
```

Feedback must refer to the exact initial response, identify a real error without revealing the reference answer, and be reviewed before setting `reviewed` to `true`. Rerun the same batch command to complete informative revisions. Correct initial answers can receive a neutral reviewed cue. `python3 analyze.py task math` saves `report.md` and `accuracy.svg` in that task-set folder. `python3 analyze.py all` saves `results/first_pass_controlled/all-report.md` and `all-accuracy.svg`. `python3 analyze.py pilot` saves the pilot report. Each separate task-set job generates its own report and chart automatically. After separate jobs finish, run `python3 analyze.py all` once to generate the combined report and chart. `TASK_SET=all` generates the combined files automatically. The job log also prints the per-set tables.

`mint_scoring.py` now follows MINT task success rules after adapting free-form chat replies to a final submitted answer: 5% numeric tolerance or substring matching for general reasoning, MINT option comparison for MMLU, MINT answer-type rules for TheoremQA, and the benchmark tests for HumanEval/MBPP. TheoremQA arithmetic is parsed safely instead of using MINT's Python `eval`; fenced code is extracted before tests. Code tests run in a timed child process with CPU and file-size limits, but this is not a security sandbox; run code tasks only on a trusted compute node. Saved controlled results use this scoring policy. MINT's permissive text matching and our final-answer extraction still require manual review before final accuracy claims. The runner enforces token ceilings and records actual usage; it does not force early-stopping responses to consume the ceiling.

The controlled JSONL files under `results/first_pass_controlled/` were copied from PACE; no model inference runs locally. The milestone pilot remains descriptive: its calls had separate limits and its numeric scorer was provisional.

### First-pass error patterns and feedback rationale

The first-pass review covers 582 unique initial responses with final text across seven task sets. These observations are preliminary and should be cited as error patterns, not final accuracy claims. The per-response record is `results/first_pass_controlled/TASK_SET/feedback-review-audit.jsonl`; `results/first_pass_controlled/feedback-review-summary.md` lists unresolved cases. Human reviewers decide which cues to approve.

| Task set | Main observed issue | Feedback implication |
| --- | --- | --- |
| MATH | Short initial budgets cut off some solutions. Several final answers use units, equations, or LaTeX forms that need answer-format review; one root-sum derivation has a located error. | Distinguish incomplete output and answer formatting from a reasoning error. Point to the derivation only when the error is verified. |
| GSM8K | A few wrong responses misread the timing or sequence in word problems. Other apparent mismatches have ambiguous wording or references. | Identify the mistaken relation between quantities without giving the arithmetic result. Hold ambiguous cases for human review. |
| TheoremQA | Answer types include booleans, numbers, lists, and option statements; several apparent errors are extraction failures or possible reference inconsistencies. One response interprets a covariance quantity differently from the question. | Verify the reference independently before giving an error cue; use a specific cue only for a located interpretation error. |
| MMLU | Some answers are given as option text, numbers, or a final “Answer: B” statement and need careful option matching. Some references appear inconsistent with the public question. | Map the response to its option before judging it. Do not tell the model the correct option letter or option text. |
| HotpotQA | Many calls have no final response text. MINT text matching can reject some yes/no sentences, aliases, and paraphrases. Other wrong responses select the wrong entity, campaign, location, or time. | Resolve semantic equivalence first. For a verified error, cue the mistaken entity link or retrieval step without naming the answer. |
| HumanEval | Most unique code responses pass the benchmark tests. A small number fail; one clearly stops before the program is complete. | Use public function behavior for cues. Never include hidden test inputs, outputs, or assertions. |
| MBPP | Several programs fail tests, and some end mid-function or define a different function name. Most test failures still lack a verified error location. | Cue an incomplete program or public interface mismatch when clear; leave unexplained failures pending rather than inventing a bug. |

The feedback files cover 582 unique responses. Check `results/first_pass_controlled/feedback-readiness.md` for the current approved and pending counts; they change as reviewers work. The 200 split calls without final text have no feedback row. A passing file check does not replace a teammate's judgment of cue quality.

The tested model receives the task prompt, its saved answer, and the feedback cue. It does **not** receive the benchmark reference or hidden coding tests from the runner. The feedback author used references and tests to judge responses, so this is reference-guided external feedback and must be described that way in the report. Exact-string leakage checks and a review of the current specific cues found no verbatim reference answers or hidden test cases in the cues; semantic leakage still requires human judgment. The runner rejects a reviewed neutral cue on a response classified as incorrect and rejects reviewed feedback for unresolved audit classifications.

### Team review: one task set per reviewer

Assign one task set to each reviewer. Ask a second reviewer to check disputed answers or cues that might reveal the answer. Work from the repository root. Do not edit the experiment result files.

| Assigned set | Unique responses | Check command |
| --- | ---: | --- |
| MATH | 143 | `python3 check_feedback_review.py --task-set math` |
| GSM8K | 50 | `python3 check_feedback_review.py --task-set gsm8k` |
| TheoremQA | 53 | `python3 check_feedback_review.py --task-set theoremqa` |
| MMLU | 120 | `python3 check_feedback_review.py --task-set mmlu` |
| HotpotQA | 20 | `python3 check_feedback_review.py --task-set hotpotqa` |
| HumanEval | 82 | `python3 check_feedback_review.py --task-set humaneval` |
| MBPP | 114 | `python3 check_feedback_review.py --task-set mbpp` |

Each reviewer works in `results/first_pass_controlled/TASK_SET/`. Match rows across files using **both** `task_id` and `initial_sha256`; one task can have different responses in different token splits.

1. **Start with `reviewed: false` rows in `feedback.jsonl`.** Find the matching row in `feedback-review-audit.jsonl` and the saved response in `75_25.jsonl`, `50_50.jsonl`, or `25_75.jsonl`. Read the task, reference, final response, and available reasoning. For `pending_review`, check whether the saved MINT score fits the response.
2. **Decide and edit.** If the response is correct, use the standard neutral cue. If you can locate an error, write one short cue pointing to it without giving the answer. Update the audit classification and evidence. Set `reviewed: true` only when the decision and cue are sound. If you cannot decide, leave it `false` and note why in the audit.
3. **Check already approved cues.** Read the existing specific cues and confirm that each identifies a real error without revealing the answer or hidden tests. Spot-check neutral cues, especially for MMLU option text, HotpotQA paraphrases, math formatting, and TheoremQA references. Correct any mistakes in both files.
4. **Check your task set.** Run `python3 check_feedback_review.py --task-set TASK_SET` (for example, `--task-set hotpotqa`). Open `results/first_pass_controlled/TASK_SET/feedback-readiness.md` to see remaining task IDs and hashes. Exit status 1 means pending or invalid rows remain; exit status 0 means file checks pass. The script cannot judge whether a cue is actually useful or indirectly reveals an answer.

After all reviewers finish, run `python3 check_feedback_review.py` for the combined readiness report. Continue to the complete second pass only when it exits with status 0 and reports no pending rows. Calls with no final response text need no feedback. Copy the reviewed feedback **and** audit files to PACE, then run the same check there.

**If `reviewed` is `false`:** the batch job still runs and reuses saved first-pass calls, but skips that response's informative revision. The response stays pending in the readiness report. Once a reviewer resolves it and sets `reviewed: true`, rerun the same batch job to add its revision.


### Reusable prompt for reference-guided informative feedback by GPT-6 Sol Light


```text
Review all seven MINT task sets under results/first_pass_controlled/ and replace the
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
