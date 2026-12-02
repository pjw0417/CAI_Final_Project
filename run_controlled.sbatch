#!/bin/bash
# Submit the same script twice per task set. First pass saves initial answers,
# generic 50/50 reviews, and the full-budget baseline. After reviewed
# feedback.jsonl is added, the second pass resumes and runs missing
# informative revisions for 75/25, 50/50, and 25/75. The 50/50 revision
# supplies Experiment 2; all three splits contribute to the combined
# Experiment 3 analysis. Saved calls are not repeated.
#SBATCH --job-name=mint-controlled
#SBATCH --nodes=1
#SBATCH --gres=gpu:H100:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=04:00:00
#SBATCH --output=mint-controlled-%j.out
set -euo pipefail
REPO_ROOT="${SLURM_SUBMIT_DIR}"
LLM_MODEL="${LLM_MODEL:-openai/gpt-oss-20b}"
TOTAL_TOKENS="${TOTAL_TOKENS:-8192}"
TASK_SET="${TASK_SET:-math}"
TASK_COUNT="${TASK_COUNT:-0}"
export HF_HOME=/storage/ice1/0/4/lheck6/CS6604_ECE6256/hf_cache
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONNOUSERSITE=1
module load anaconda3 2>/dev/null || true
source /usr/local/pace-apps/manual/packages/anaconda3/2023.03/etc/profile.d/conda.sh
conda activate /storage/ice1/0/4/lheck6/CS6604_ECE6256/envs/CAI_A4
PYTHON=/storage/ice1/0/4/lheck6/CS6604_ECE6256/envs/CAI_A4/bin/python
cd "${REPO_ROOT}"
if [[ "${TASK_SET}" == "all" ]]; then
    VLLM_LOG="results/controlled/vllm-${SLURM_JOB_ID}.log"
else
    VLLM_LOG="results/controlled/${TASK_SET}/vllm-${SLURM_JOB_ID}.log"
fi
mkdir -p "$(dirname "${VLLM_LOG}")"
PORT=$((20000 + SLURM_JOB_ID % 20000))
"${PYTHON}" -m vllm.entrypoints.openai.api_server --model "${LLM_MODEL}" --host 127.0.0.1 --port "${PORT}" --dtype bfloat16 --max-model-len 16384 --tensor-parallel-size 1 --gpu-memory-utilization 0.60 --seed 42 > "${VLLM_LOG}" 2>&1 &
VLLM_PID=$!
trap 'kill "${VLLM_PID}" 2>/dev/null || true' EXIT
for attempt in $(seq 1 240); do
    if curl -fsS "http://127.0.0.1:${PORT}/health" >/dev/null 2>&1; then break; fi
    if ! kill -0 "${VLLM_PID}" 2>/dev/null; then tail -n 40 "${VLLM_LOG}"; exit 1; fi
    sleep 5
done
if [[ "${TASK_SET}" == "all" ]]; then
    TASK_SETS=(math gsm8k theoremqa mmlu hotpotqa humaneval mbpp)
else
    TASK_SETS=("${TASK_SET}")
fi
for CURRENT_SET in "${TASK_SETS[@]}"; do
    CODE_SCORING=()
    if [[ "${CURRENT_SET}" == "humaneval" || "${CURRENT_SET}" == "mbpp" ]]; then CODE_SCORING=(--code-scoring); fi
    REPORT_DIR="results/controlled/${CURRENT_SET}"
    echo "Task set: ${CURRENT_SET}; results: ${REPORT_DIR}; feedback: ${REPORT_DIR}/feedback.jsonl"
    echo "The runner resumes saved calls and runs informative revisions only where reviewed feedback matches."
    "${PYTHON}" controlled_experiments.py --task-set "${CURRENT_SET}" "${CODE_SCORING[@]}" --base-url "http://127.0.0.1:${PORT}/v1" --model "${LLM_MODEL}" --count "${TASK_COUNT}" --total-tokens "${TOTAL_TOKENS}"
    "${PYTHON}" analyze.py task "${CURRENT_SET}"
done

if [[ "${TASK_SET}" == "all" ]]; then "${PYTHON}" analyze.py all; fi
