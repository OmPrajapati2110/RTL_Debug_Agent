# Evaluation: agent_v3 (lmstudio / qwen/qwen3.5-9b)

k = 3, trials per case = 3, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@3 | pass^3 |
|---|---|---|---|---|
| overall | 8 | 0.04 | 0.12 | 0.00 |
| hard | 8 | 0.04 | 0.12 | 0.00 |
| escaped_bug | 8 | 0.04 | 0.12 | 0.00 |

Total cost $0.0000 (mean $0.0000/trial); tokens 1735270 in / 516948 out; mean 410.2s and 12.5 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 2 (wrong: 1). Formally proven final designs: 4/24 checked. Valid agent-written regression tests: 0. Guard rejections: 1. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| d01_skid_buffer | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d02_credit_flow | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d03_warp_sched | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d04_secded | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d05_scoreboard | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
| d06_plru4 | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d07_fifo_handshake | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d08_axi_wrap | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
