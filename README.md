# MINT Feedback Experiments

This project tests whether `openai/gpt-oss-20b` benefits from revising an answer under a fixed **8,192 generated-token ceiling**. The ceiling is shared between the initial answer and one revision; actual token use can be lower. We evaluate seven [MINT task sets](https://github.com/xingyaoww/mint-bench): MATH, GSM8K, TheoremQA, MMLU, HotpotQA, HumanEval, and MBPP.

## Experiment workflow

1. **Pilot:** Run MATH tasks with different per-call token limits and an optional generic review. The pilot is exploratory, not a fixed-budget comparison.
2. **First controlled run:** Save initial answers for 75/25, 50/50, and 25/75 initial/revision token splits. Also run a generic review of the saved 50/50 answer and a single answer with the full allowance.
3. **Feedback preparation:** GPT-6 Sol Light drafts reference-guided, response-specific cues using the [feedback prompt](prompt.md). Human reviewers check the task, reference, response, and scoring evidence before approving each cue. Correct answers receive a neutral cue; error cues identify a problem without giving away the answer or hidden code tests.
4. **Second controlled run:** Resume saved records and run informative revisions only when approved feedback matches the task ID and SHA-256 hash of the exact initial response. Calls with no final response text cannot be revised; unresolved feedback remains pending.

The tested model receives its initial answer and approved cue, not the benchmark reference. Temperature is zero in the controlled runs. `mint_scoring.py` applies the project's MINT-based scoring to extracted final answers, including benchmark tests for code.

## Research questions and findings

### RQ1: Does one initial/revision token split consistently perform best?

- **H1: Not supported.** No split consistently won on matched completed tasks.
- **Coverage:** Of 452 assigned tasks per split, 396 reached informative revision at 75/25, 388 at 50/50, and 360 at 25/75.
- **Interpretation:** Giving the initial answer only 25% of the ceiling more often left no final text to revise.

### RQ2: Does informative feedback beat generic self-review?

- **H2: Partially supported.** Informative feedback improved MBPP accuracy by 20.5 percentage points on 78 matched 50/50 tasks (95% paired bootstrap interval: +10.3 to +30.8). MATH, GSM8K, TheoremQA, MMLU, HotpotQA, and HumanEval showed no similarly clear gain.
- **Possible explanations:** Specific cues may help locate unmet behavior in MBPP code. The model may already be familiar with widely used MATH and GSM8K problems, and their high accuracy leaves less room to improve. For TheoremQA's concept questions and HotpotQA's fact-linking questions, giving a useful cue without revealing the answer may be difficult.

### RQ3: Does informative revision beat one full-budget answer?

- **H3: Partially supported.** The mean across three informative splits exceeded a single answer on matched MBPP tasks by 22.8 points and MMLU tasks by 11.4 points. MATH, GSM8K, TheoremQA, HotpotQA, and HumanEval showed no clear advantage.
- **Possible explanations:** A specific cue may help repair MBPP code that misses required behavior; MBPP also had more room to improve than HumanEval, whose single-answer success was already 91.1%. On multiple-choice MMLU questions, an error cue may prompt reconsideration of a small set of alternatives.
- **Comparison:** The three-split mean averages separate outcomes; it is not a combined answer.

The possible explanations were not tested directly.

## Limitations and future work

Results come from one run per condition, one model, one 8,192-token ceiling, and one revision round. Matched comparisons exclude missing revisions, which may select easier tasks; all-task summaries count them as unsuccessful. Only 15 of 43 HotpotQA tasks entered the three-split comparison, and four MBPP responses lacked approved feedback. Answer extraction, ambiguous references, benchmark scoring, and multiple comparisons also limit conclusions about small differences.

Future experiments should vary token ceilings, models, and feedback rules; repeat runs; and test several feedback rounds and longer interactions. Creative and cooperative real-world tasks would also show whether revision helps when quality cannot be reduced to a correct/incorrect benchmark score.

## Reproduction

Initialize the benchmark at the committed submodule revision (`3f7f12c10bf763be1e6dbdeb42feb57624121f61`):

```bash
git submodule update --init mint-bench
```

[commands.md](commands.md) gives the PACE environment setup, seven task-set submissions, feedback review, and second-pass commands. From the project root, these commands regenerate the main tables and figures from saved results:

| Output | Command |
| --- | --- |
| Pilot report, `results/pilot/pilot-report.md` | `python3 analyze.py pilot` |
| Combined results table, `results/controlled/all-report.md` | `python3 analyze.py all` |
| Matched accuracy differences, `all-paired.svg` | `python3 analyze.py all` |
| All-task success, `all-accuracy.svg` | `python3 analyze.py all` |
| Repairs and regressions, `all-transitions.svg` | `python3 analyze.py all` |
| A task-set report and `accuracy.svg` | `python3 analyze.py task TASK_SET` |

For `TASK_SET`, use `math`, `gsm8k`, `theoremqa`, `mmlu`, `hotpotqa`, `humaneval`, or `mbpp`. Each `results/controlled/TASK_SET/` folder also holds the saved JSONL records. The original [proposal](docs/proposal.pdf) and [milestone](docs/milestone.pdf) are in `docs/`.

### Seeds, dependencies, and prompts

The vLLM server used seed `42`; model calls used temperature `0`. The paired bootstrap analysis used `random.Random(42)` and 10,000 resamples. The MINT source is pinned by the Git submodule commit above. We used the shared PACE Conda environment for Assignment 4 (A4), identified in [commands.md](commands.md). Its exact installed package versions were not archived in this repository.

The model-facing prompt text below is verbatim; `{prompt}` is replaced by the MINT task prompt. The pilot uses the reasoning initial prompt and generic review text. The controlled run uses the reasoning or code initial prompt, then appends the relevant revision suffix to the feedback cue.

````text
Reasoning initial: Solve this problem. End with your final answer in <answer>...</answer>.

{prompt}

Code initial: Write Python code that solves this task. Put only executable Python in a ```python code block.

{prompt}

Generic review: Review your answer for errors. End with your final answer in <answer>...</answer>.
Neutral informative cue: No specific error was identified. Verify your reasoning and final answer.
Reasoning revision suffix:  End with your final answer in <answer>...</answer>.
Code revision suffix:  Put only executable Python in a ```python code block.
````

The two revision suffixes begin with one space. The complete feedback-drafting instructions used with GPT-6 Sol Light are in [prompt.md](prompt.md). Every response-specific cue sent to the tested model is saved verbatim in its task set's `feedback.jsonl`; `feedback-review-audit.jsonl` records human review decisions. The [feedback readiness report](results/controlled/feedback-readiness.md) records unresolved cases.

### Data and compute statement

The seven benchmark task sets come from [MINT](https://github.com/xingyaoww/mint-bench). Its repository is licensed under Apache 2.0; the underlying task sets may have separate terms that must be checked before redistributing their data. This study collected no new participant data. Saved records contain benchmark prompts and references, model outputs, feedback, scores, and token and runtime measurements. Human reviewers inspected feedback and uncertain scoring cases; unapproved cues were withheld from informative revision.

The pilot and controlled batch scripts request one NVIDIA H100 GPU each and serve `openai/gpt-oss-20b` locally through vLLM. Each of the seven task sets ran as a separate job in both passes: 14 jobs at about three hours each give approximately **42 H100 GPU-hours**. The pilot took about two additional H100 GPU-hours, for approximately **44 H100 GPU-hours** in total. Local model inference had no inference API charge; the cost of GPT-6 Sol Light feedback drafting is not recorded here.

### Appendix: team contributions and AI tools

- **Jungwoo Park:** Experiment design, pilot study, first controlled run, feedback preparation and human review, second controlled run, and graphs and charts.
- **Harinishree Sathu:** Ideation; Feedback Review; Data Analysis; Initial Draft (Introduction & Future Work); Revision
- **Sree Medha Gadde:** Feed-back and revision for MMLU and HotpotQA as well as second-pass; Figures
- **Kasey Lowe:** Feedback preparation and human review for HumanEval and MBPP

**AI tools.** We used GPT-6 Sol Light to draft feedback using [prompt.md](prompt.md), and humans checked the cues before the second run. Codex (GPT-6 Sol Light) and Claude Code also helped develop the experimental design and refine the presentation of results, including the charts. The authors reviewed its suggestions and made the final decisions about the methods, analysis, and figures.
