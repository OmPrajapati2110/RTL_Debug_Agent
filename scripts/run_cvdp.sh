#!/usr/bin/env bash
# NVIDIA CVDP debugging problems (cid016): import them (once), then baseline vs agent v3 x K trials, then a dashboard.
#
#   bash scripts/run_cvdp.sh                       # GPT-6 Luna, K=3 (~$1-2)
#   PROVIDER=lmstudio SYSTEMS="agent_v3" K=1 bash scripts/run_cvdp.sh
#
# Needs cocotb (pip install -r requirements.txt) and Icarus Verilog. Safe to stop and run again (--resume).
# Output: eval/results/cvdp_*/ and submission/DASHBOARD_cvdp.html.
set -uo pipefail
cd "$(dirname "$0")/.."

PROVIDER="${PROVIDER:-openai}"
MODEL="${MODEL:-gpt-6-luna}"
K="${K:-3}"
SYSTEMS="${SYSTEMS:-baseline agent_v3}"
WORKERS="${WORKERS:-4}"
BUDGET="${BUDGET:-3.00}"
TRIAL_TIMEOUT="${TRIAL_TIMEOUT:-900}"

if [ -d .venv ]; then source .venv/bin/activate; fi
if [ "$PROVIDER" = "lmstudio" ]; then WORKERS=1; MODEL="${MODEL#gpt-6-luna}"; fi
SAFE_MODEL="$(echo "${MODEL:-default}" | tr '/:' '__')"
LOG="eval/results/cvdp_run_$(date +%Y%m%d-%H%M).log"
mkdir -p eval/results
exec > >(tee -a "$LOG") 2>&1
if command -v caffeinate >/dev/null; then KEEP_AWAKE=(caffeinate -dimsu); else KEEP_AWAKE=(); fi
MODEL_ARG=()
if [ -n "$MODEL" ]; then MODEL_ARG=(--model "$MODEL"); fi

if [ ! -f cases_cvdp/CVDP_IMPORT.json ]; then python -m eval.cvdp import; fi
echo "== NVIDIA CVDP cid016: provider=$PROVIDER model=${MODEL:-default} K=$K systems=[$SYSTEMS]"
DIRS=""
for SYS in $SYSTEMS; do
  TAG="cvdp_${SYS}_${PROVIDER}_${SAFE_MODEL}_k${K}"
  DIRS="$DIRS eval/results/$TAG"
  echo; echo "== $SYS -> eval/results/$TAG"
  ${KEEP_AWAKE[@]+"${KEEP_AWAKE[@]}"} python -m eval.run_eval --system "$SYS" --provider "$PROVIDER" \
      ${MODEL_ARG[@]+"${MODEL_ARG[@]}"} --cases-dir cases_cvdp --split cvdp --k "$K" --workers "$WORKERS" \
      --trial-timeout "$TRIAL_TIMEOUT" --tag "$TAG" --resume --budget "$BUDGET" | grep -v "^|"
done
echo; echo "== comparison"
python -m eval.run_eval --compare $DIRS
python -m eval.make_dashboard $DIRS --out submission/DASHBOARD_cvdp.html --title "RTL Debug Agent: NVIDIA CVDP debugging problems"
echo "Done. Open submission/DASHBOARD_cvdp.html. Log: $LOG"
