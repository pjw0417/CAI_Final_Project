# Feedback-drafting prompt

The following prompt was used to draft reference-guided informative feedback with GPT-6 Sol Light. Human review was required before a cue could be used in the second controlled run.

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
