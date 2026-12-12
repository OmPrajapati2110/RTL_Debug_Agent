#!/usr/bin/env bash
# DV hard tier: the 8 escaped-bug cases (d01-d08) x K trials for each system, then a dashboard.
#
#   bash scripts/run_hard.sh                                   # GPT-6 Luna, K=3, baseline + agent v1/v2/v3 (~$0.30)
#   PROVIDER=lmstudio SYSTEMS="agent_v3" bash scripts/run_hard.sh   # local model in LM Studio (free, slow)
#
# Safe to stop and run again: finished trials are kept (--resume). Output: eval/results/hard_*/ and
# submission/DASHBOARD_hard.html.
set -uo pipefail
cd "$(dirname "$0")/.."

PROVIDER="${PROVIDER:-openai}"
MODEL="${MODEL:-gpt-6-luna}"
K="${K:-3}"
SYSTEMS="${SYSTEMS:-baseline agent_v1 agent_v2 agent_v3}"
WORKERS="${WORKERS:-4}"
BUDGET="${BUDGET:-1.50}"
TRIAL_TIMEOUT="${TRIAL_TIMEOUT:-900}"

if [ -d .venv ]; then source .venv/bin/activate; fi
if [ "$PROVIDER" = "lmstudio" ]; then WORKERS=1; MODEL="${MODEL#gpt-6-luna}"; fi
SAFE_MODEL="$(echo "${MODEL:-default}" | tr '/:' '__')"
LOG="eval/results/hard_run_$(date +%Y%m%d-%H%M).log"
mkdir -p eval/results
exec > >(tee -a "$LOG") 2>&1
if command -v caffeinate >/dev/null; then KEEP_AWAKE=(caffeinate -dimsu); else KEEP_AWAKE=(); fi
MODEL_ARG=()
if [ -n "$MODEL" ]; then MODEL_ARG=(--model "$MODEL"); fi

echo "== DV hard tier: provider=$PROVIDER model=${MODEL:-default} K=$K systems=[$SYSTEMS]"
DIRS=""
for SYS in $SYSTEMS; do
  TAG="hard_${SYS}_${PROVIDER}_${SAFE_MODEL}_k${K}"
  DIRS="$DIRS eval/results/$TAG"
  echo; echo "== $SYS -> eval/results/$TAG"
  ${KEEP_AWAKE[@]+"${KEEP_AWAKE[@]}"} python -m eval.run_eval --system "$SYS" --provider "$PROVIDER" \
      ${MODEL_ARG[@]+"${MODEL_ARG[@]}"} --split hard --k "$K" --workers "$WORKERS" \
      --trial-timeout "$TRIAL_TIMEOUT" --tag "$TAG" --resume --budget "$BUDGET" | grep -v "^|"
done
echo; echo "== comparison"
python -m eval.run_eval --compare $DIRS
python -m eval.make_dashboard $DIRS --out submission/DASHBOARD_hard.html --title "RTL Debug Agent: DV hard tier (escaped bugs)"
echo "Done. Open submission/DASHBOARD_hard.html. Log: $LOG"
