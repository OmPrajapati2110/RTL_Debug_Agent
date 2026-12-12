# Evaluation: agent_v3 (lmstudio / nvidia-nemotron-nano-9b-v2-4bits)

k = 1, trials per case = 1, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@1 | pass^1 |
|---|---|---|---|---|
| overall | 4 | 0.00 | 0.00 | 0.00 |
| dev | 1 | 0.00 | 0.00 | 0.00 |
| heldout | 1 | 0.00 | 0.00 | 0.00 |
| hard | 2 | 0.00 | 0.00 | 0.00 |
| escaped_bug | 2 | 0.00 | 0.00 | 0.00 |
| ordinary | 2 | 0.00 | 0.00 | 0.00 |

Total cost $0.0000 (mean $0.0000/trial); tokens 320799 in / 8791 out; mean 56.7s and 18.2 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 0 (wrong: 0). Formally proven final designs: 0/4 checked. Valid agent-written regression tests: 0. Guard rejections: 24. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| c19_sync_fifo | dev | ordinary | 0/1 | 0.00 | 0.00 |
| d01_skid_buffer | hard | escaped_bug | 0/1 | 0.00 | 0.00 |
| d05_scoreboard | hard | escaped_bug | 0/1 | 0.00 | 0.00 |
| h06_rr_arbiter | heldout | ordinary | 0/1 | 0.00 | 0.00 |
