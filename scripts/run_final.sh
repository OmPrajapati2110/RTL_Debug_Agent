#!/usr/bin/env bash
# Final evaluation: all 40 cases x K trials for baseline, agent v1, v2 and v3, then the report and dashboard.
#
#   bash scripts/run_final.sh                       # gpt-4o-mini (needs OPENAI_API_KEY in .env), K=3, ~1-2 h, ~$3-4
#   PROVIDER=lmstudio bash scripts/run_final.sh     # local model in LM Studio (free, slow: start before bed)
#   K=2 SYSTEMS="baseline agent_v2 agent_v3" bash scripts/run_final.sh
#
# Safe to stop (Ctrl+C) and run again: finished trials are kept (--resume) and only the rest are run.
# On a Mac it keeps the laptop awake while running (caffeinate). Output: eval/results/final_*/ and
# submission/DASHBOARD.html (open it in a browser).
set -uo pipefail
cd "$(dirname "$0")/.."

PROVIDER="${PROVIDER:-openai}"
MODEL="${MODEL:-}"
K="${K:-3}"
SYSTEMS="${SYSTEMS:-baseline agent_v1 agent_v2 agent_v3}"
WORKERS="${WORKERS:-4}"
BUDGET="${BUDGET:-4.50}"          # USD cap across ALL systems (cloud models only)
TRIAL_TIMEOUT="${TRIAL_TIMEOUT:-600}"
# Runs from other models / earlier versions, shown only in the dashboard's model comparison table.
# Default: the first-version Nemotron results. OTHER="" turns it off.
OTHER="${OTHER-eval/results/baseline_k2 eval/results/agent_v1_k2}"

if [ -d .venv ]; then source .venv/bin/activate; fi
LOG="eval/results/final_run_$(date +%Y%m%d-%H%M).log"
mkdir -p eval/results
exec > >(tee -a "$LOG") 2>&1

echo "== RTL Debug Agent final evaluation =="
echo "provider=$PROVIDER model=${MODEL:-default} K=$K systems=[$SYSTEMS] workers=$WORKERS budget=\$$BUDGET"
command -v iverilog >/dev/null || { echo "ERROR: iverilog missing. macOS: brew install icarus-verilog   Ubuntu/WSL: sudo apt install iverilog"; exit 1; }
if python -c "from rtl_agent.verify import formal_available as f; import sys; sys.exit(0 if f() else 1)"; then
  echo "formal tools: found (v3 will require proofs; dashboard shows proof rates)"
else
  echo "formal tools: NOT found -> v3 runs without proofs. Install: bash scripts/setup_formal_mac.sh"
fi

echo "-- offline tests"
python -m pytest -q || { echo "tests failed; fix before spending money"; exit 1; }

MODEL_ARG=()
if [ -n "$MODEL" ]; then MODEL_ARG=(--model "$MODEL"); fi
SAFE_MODEL="$(echo "${MODEL:-default}" | tr '/:' '__')"
if [ "$PROVIDER" = "lmstudio" ]; then WORKERS=1; fi

if command -v caffeinate >/dev/null; then KEEP_AWAKE=(caffeinate -dimsu); else KEEP_AWAKE=(); fi

spent() {
  python - "$@" <<'EOF'
import json, sys, glob
tot = 0.0
for f in glob.glob("eval/results/final_*/trials.jsonl"):
    for l in open(f):
        if l.strip():
            tot += json.loads(l).get("cost_usd", 0)
print(f"{tot:.4f}")
EOF
}

for SYS in $SYSTEMS; do
  TAG="final_${SYS}_${PROVIDER}_${SAFE_MODEL}_k${K}"
  LEFT=$(python -c "print(max(0.0, $BUDGET - $(spent)))")
  echo; echo "== $SYS -> eval/results/$TAG  (budget left \$$LEFT)"
  ${KEEP_AWAKE[@]+"${KEEP_AWAKE[@]}"} python -m eval.run_eval --system "$SYS" --provider "$PROVIDER" \
      ${MODEL_ARG[@]+"${MODEL_ARG[@]}"} --k "$K" --workers "$WORKERS" --trial-timeout "$TRIAL_TIMEOUT" \
      --tag "$TAG" --resume --budget "$LEFT" | grep -v "^|"
done

echo; echo "== comparison"
DIRS=$(ls -d eval/results/final_*_${PROVIDER}_${SAFE_MODEL}_k${K} 2>/dev/null)
python -m eval.run_eval --compare $DIRS
OTHER_DIRS=""
for d in $OTHER; do if [ -f "$d/trials.jsonl" ]; then OTHER_DIRS="$OTHER_DIRS $d"; fi; done
if [ -n "$OTHER_DIRS" ]; then
  python -m eval.make_dashboard $DIRS --other $OTHER_DIRS --out submission/DASHBOARD.html
else
  python -m eval.make_dashboard $DIRS --out submission/DASHBOARD.html
fi
echo; echo "Done. Total spent: \$$(spent). Open submission/DASHBOARD.html. Log: $LOG"
