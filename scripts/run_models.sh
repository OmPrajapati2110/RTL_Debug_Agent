#!/usr/bin/env bash
# The same agent on other models, for the "same agent, different AI models" comparison. Keeps the GPT-6 Luna
# results as the main ones. Safe to stop and run again (finished trials are kept).
#
#   bash scripts/run_models.sh            # Claude Haiku 5.5 (baseline + v3, 3 tries) and GPT-6 Sol (v3, 1 try)
#   ONLY=haiku bash scripts/run_models.sh # one of: haiku, sol, nvidia
#
# Rough cost: Haiku about $1-2, Sol about $5 (cap: BUDGET, default $8 for this script).
# nvidia: a big open model on NVIDIA's hosted service (free credits; needs NVIDIA_API_KEY in .env), v3 + baseline, 1 try.
set -uo pipefail
cd "$(dirname "$0")/.."
if [ -d .venv ]; then source .venv/bin/activate; fi
ONLY="${ONLY:-haiku sol}"
BUDGET="${BUDGET:-8}"
NVIDIA_MODEL="${NVIDIA_MODEL:-qwen/qwen3-coder-480b-a35b-instruct}"
if command -v caffeinate >/dev/null; then KEEP=(caffeinate -dimsu); else KEEP=(); fi
LOG="eval/results/models_run_$(date +%Y%m%d-%H%M).log"
exec > >(tee -a "$LOG") 2>&1

run() {  # provider model system k workers
  local safe; safe="$(echo "$2" | tr '/:' '__')"
  local tag="final_${3}_${1}_${safe}_k${4}"
  echo; echo "== $3 on $1/$2, $4 tries -> eval/results/$tag"
  ${KEEP[@]+"${KEEP[@]}"} python -m eval.run_eval --system "$3" --provider "$1" --model "$2" --k "$4" \
      --workers "$5" --tag "$tag" --resume --budget "$BUDGET" | grep -v "^|"
}
for m in $ONLY; do
  case "$m" in
    haiku)  run anthropic claude-haiku-5-5 baseline 3 4; run anthropic claude-haiku-5-5 agent_v3 3 4 ;;
    sol)    run openai gpt-6-sol agent_v3 1 4 ;;
    nvidia) run nvidia "$NVIDIA_MODEL" baseline 1 2; run nvidia "$NVIDIA_MODEL" agent_v3 1 2 ;;
    *) echo "unknown: $m (use haiku, sol or nvidia)" ;;
  esac
done
bash scripts/make_dashboard.sh
echo "Done. Open submission/DASHBOARD.html (the 'same agent, different AI models' table). Log: $LOG"
