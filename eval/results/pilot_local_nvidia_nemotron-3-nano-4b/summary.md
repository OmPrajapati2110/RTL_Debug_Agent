# Evaluation: agent_v3 (lmstudio / nvidia/nemotron-3-nano-4b)

k = 1, trials per case = 1, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@1 | pass^1 |
|---|---|---|---|---|
| overall | 4 | 0.50 | 0.50 | 0.50 |
| dev | 1 | 1.00 | 1.00 | 1.00 |
| heldout | 1 | 0.00 | 0.00 | 0.00 |
| hard | 2 | 0.50 | 0.50 | 0.50 |
| escaped_bug | 2 | 0.50 | 0.50 | 0.50 |
| ordinary | 2 | 0.50 | 0.50 | 0.50 |

Total cost $0.0000 (mean $0.0000/trial); tokens 316767 in / 61550 out; mean 247.8s and 13.2 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 3 (wrong: 1). Formally proven final designs: 3/4 checked. Valid agent-written regression tests: 0. Guard rejections: 1. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| c19_sync_fifo | dev | ordinary | 1/1 | 1.00 | 1.00 |
| d01_skid_buffer | hard | escaped_bug | 1/1 | 1.00 | 1.00 |
| d05_scoreboard | hard | escaped_bug | 0/1 | 0.00 | 0.00 |
| h06_rr_arbiter | heldout | ordinary | 0/1 | 0.00 | 0.00 |
