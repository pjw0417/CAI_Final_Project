# Controlled MINT experiment commands

Use the same model, task IDs, temperature, and total token allowance on both passes. Defaults are `openai/gpt-oss-20b`, all tasks in the selected set, temperature 0, and 8,192 generated tokens. The working result location is `results/controlled/TASK_SET/`.

The controlled batch script requests one H100 GPU with vLLM tensor parallel size 1, matching the saved first-pass hardware.

## 1. Check the shared environment and model cache

```bash
module load anaconda3
source /usr/local/pace-apps/manual/packages/anaconda3/2023.03/etc/profile.d/conda.sh
conda activate /storage/ice1/0/4/lheck6/CS6604_ECE6256/envs/CAI_A4
export HF_HOME=/storage/ice1/0/4/lheck6/CS6604_ECE6256/hf_cache
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export PYTHONNOUSERSITE=1
python -c 'import vllm; print("vLLM", vllm.__version__)'
ls "$HF_HOME/hub/models--openai--gpt-oss-20b/snapshots"
```

## 2. Copy scripts to PACE

From the local Mac project root. Replace `<PACE_USERNAME>` with your PACE login, `<PACE_PROJECT_PATH>` with the absolute path to the repository on PACE, and `/path/to/CAI_Final_Project` with your local checkout path:

```bash
cd "/path/to/CAI_Final_Project"
rsync -av run_controlled.sbatch controlled_experiments.py mint_scoring.py pilot_math.py analyze.py report_charts.py check_feedback_review.py \
  "<PACE_USERNAME>@login-ice.pace.gatech.edu:<PACE_PROJECT_PATH>/"
```

## 3. First pass

Run on PACE. Each line submits a separate job. Submit each task set only once at a time.

```bash
cd "<PACE_PROJECT_PATH>"
git submodule update --init mint-bench
sbatch --export=ALL,TASK_SET=math run_controlled.sbatch
sbatch --export=ALL,TASK_SET=gsm8k run_controlled.sbatch
sbatch --export=ALL,TASK_SET=theoremqa run_controlled.sbatch
sbatch --export=ALL,TASK_SET=mmlu run_controlled.sbatch
sbatch --export=ALL,TASK_SET=hotpotqa run_controlled.sbatch
sbatch --export=ALL,TASK_SET=humaneval run_controlled.sbatch
sbatch --export=ALL,TASK_SET=mbpp run_controlled.sbatch
```

The first pass saves initial responses, generic reviews, and single-call baselines. Informative revisions wait for reviewed feedback. The runner resumes saved calls if interrupted.

## 4. Copy results to the Mac

```bash
rsync -avz "<PACE_USERNAME>@login-ice.pace.gatech.edu:<PACE_PROJECT_PATH>/results/controlled/" \
  "/path/to/CAI_Final_Project/results/controlled/"
```

For the current study, the result files already exist locally in this directory. Copy this complete directory to PACE before another pass so the runner can reuse its saved calls. The runner now reads `results/controlled/`; verify the saved JSONL files are there before submitting a job.

## 5. Review feedback locally

Match each cue to the saved initial response by task ID and SHA-256 hash. Check the full task, reference, final response, reasoning, and current MINT score. Use the standard neutral cue for a verified correct response and a specific, answer-free cue for a located error. Keep uncertain cases `reviewed: false`. For `pending_review` audit rows, update the classification and evidence after checking. Do not edit the experiment JSONL files. See the [README team-review checklist](README.md#team-review-one-task-set-per-reviewer).

```bash
cd "/path/to/CAI_Final_Project"
python3 check_feedback_review.py --task-set hotpotqa
python3 check_feedback_review.py
```

The first command checks one assigned set and writes `results/controlled/hotpotqa/feedback-readiness.md`; substitute any other task-set name. The second writes the combined `results/controlled/feedback-readiness.md`. Exit status 1 means issues remain. A zero status checks file consistency and approval; human reviewers must still judge cue accuracy and indirect answer leakage.

## 6. Copy working results and feedback to PACE

```bash
rsync -av results/controlled/ \
  "<PACE_USERNAME>@login-ice.pace.gatech.edu:<PACE_PROJECT_PATH>/results/controlled/"
```

Check the files on PACE before the second pass:

```bash
cd "<PACE_PROJECT_PATH>"
python3 check_feedback_review.py
```

Exit status 1 lists unresolved rows. The runner can still process approved feedback; it skips unresolved informative revisions. Record the skipped cases and exclude them from matched feedback comparisons until resolved.

## 7. Second pass

Submit the same task-set batch commands from step 3 after transferring reviewed feedback. The runner reuses saved initial calls and appends informative revisions to the three split JSONL files. It skips unapproved feedback and calls with no final response text.

## 8. Reports

After copying the updated results to the Mac using step 4:

```bash
cd "/path/to/CAI_Final_Project"
for task_set in math gsm8k theoremqa mmlu hotpotqa humaneval mbpp; do
  python3 analyze.py task "${task_set}"
done
python3 analyze.py all
```

Each set gets `report.md` and `accuracy.svg`. The [combined report](results/controlled/all-report.md) and its accuracy, matched-comparison, and transition charts are in `results/controlled/`. Charts show all-task success and matched-task differences; reports show coverage, repair rates, token use, and inference time. Pending feedback counts as an unsuccessful final answer until its revision runs. The project applies MINT task success rules to extracted final chat answers and uses safe arithmetic for TheoremQA.
