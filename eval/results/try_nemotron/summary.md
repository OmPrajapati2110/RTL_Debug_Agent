# Evaluation: agent_v1 (lmstudio / nvidia/nemotron-3-nano-4b)

k = 1, trials per case = 1, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@1 | pass^1 |
|---|---|---|---|---|
| overall | 1 | 0.00 | 0.00 | 0.00 |
| dev | 1 | 0.00 | 0.00 | 0.00 |
| ordinary | 1 | 0.00 | 0.00 | 0.00 |

Total cost $0.0000 (mean $0.0000/trial); tokens 14631 in / 3418 out; mean 71.2s and 7.0 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| c01_bcd_counter | dev | ordinary | 0/1 | 0.00 | 0.00 |
