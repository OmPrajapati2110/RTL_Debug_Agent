# Evaluation: agent_v3 (openai / gpt-6.1-terra)

k = 3, trials per case = 3, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@3 | pass^3 |
|---|---|---|---|---|
| overall | 8 | 1.00 | 1.00 | 1.00 |
| hard | 8 | 1.00 | 1.00 | 1.00 |
| escaped_bug | 8 | 1.00 | 1.00 | 1.00 |

Total cost $0.7899 (mean $0.0329/trial); tokens 614400 in / 35107 out; mean 28.0s and 6.3 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 24 (wrong: 0). Formally proven final designs: 24/24 checked. Valid agent-written regression tests: 23. Guard rejections: 0. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| d01_skid_buffer | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d02_credit_flow | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d03_warp_sched | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d04_secded | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d05_scoreboard | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d06_plru4 | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d07_fifo_handshake | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d08_axi_wrap | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
