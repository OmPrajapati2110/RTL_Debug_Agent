#!/usr/bin/env bash
# First-version evaluation (baseline + agent_v1, k = 3) and submission files.
# Run from the project folder:  bash scripts/run_first_version.sh
# Re-running skips any system whose results already exist (set FORCE=1 to redo).
set -euo pipefail
cd "$(dirname "$0")/.."
PY=.venv/bin/python
[ -x "$PY" ] || PY=python3
K=${K:-3}
WORKERS=${WORKERS:-3}
PROVIDER=${PROVIDER:-openai}   # openai | anthropic | oracle (SIMULATED harness check, not real results)
MODEL=${MODEL:-}               # e.g. MODEL=gpt-6-luna, or PROVIDER=anthropic (defaults to claude-haiku-5-5)
MODEL_ARG=()
[ -n "$MODEL" ] && MODEL_ARG=(--model "$MODEL")

if [ "$PROVIDER" = "openai" ] && { [ ! -f .env ] || grep -q "sk-your-key-here" .env; }; then
  echo "Put your OpenAI API key in .env first (open -e .env)."; exit 1
fi
if [ "$PROVIDER" = "anthropic" ] && { [ ! -f .env ] || grep -q "your-anthropic-key-here" .env; }; then
  echo "Put your Anthropic API key in .env first (open -e .env)."; exit 1
fi

echo "==> Offline tests"
$PY -m pytest -q

for SYS in baseline agent_v1; do
  TAG="${SYS}_k${K}"
  if [ -f "eval/results/$TAG/summary.json" ] && [ "${FORCE:-0}" != "1" ]; then
    echo "==> $SYS: results already in eval/results/$TAG (skipping; FORCE=1 to redo)"
  else
    echo "==> Evaluating $SYS on 23 cases x $K trials"
    $PY -m eval.run_eval --system "$SYS" --provider "$PROVIDER" ${MODEL_ARG[@]+"${MODEL_ARG[@]}"} --k "$K" --workers "$WORKERS" --tag "$TAG"
  fi
done

echo "==> Building result tables and failure excerpts"
$PY -m eval.make_report --baseline "eval/results/baseline_k${K}" --v1 "eval/results/agent_v1_k${K}"

echo "==> Building submission PDFs"
$PY scripts/build_submission.py || true

echo
echo "Done. Look at submission/RESULTS.md and submission/FAILURE_EXCERPTS.md."
echo "Next: write docs/FAILURE_ANALYSIS.md (or send both files to Claude), then run:"
echo "  .venv/bin/python scripts/build_submission.py   and   bash scripts/finalize.sh"
