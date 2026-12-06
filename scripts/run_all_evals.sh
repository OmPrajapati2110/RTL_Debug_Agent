#!/usr/bin/env bash
# Full evaluation: baseline, first version, final version on the same 23 cases, same k and budgets.
# Estimated cost with gpt-4o-mini: about $1-2 total. Needs OPENAI_API_KEY in .env.
set -euo pipefail
K=${K:-3}
python -m eval.run_eval --system baseline --k "$K" --tag baseline_k$K
python -m eval.run_eval --system agent_v1 --k "$K" --tag agent_v1_k$K
python -m eval.run_eval --system agent_v2 --k "$K" --tag agent_v2_k$K
python -m eval.run_eval --compare eval/results/baseline_k$K eval/results/agent_v1_k$K eval/results/agent_v2_k$K
