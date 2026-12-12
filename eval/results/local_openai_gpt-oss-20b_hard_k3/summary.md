# Evaluation: agent_v3 (lmstudio / openai/gpt-oss-20b)

k = 3, trials per case = 3, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@3 | pass^3 |
|---|---|---|---|---|
| overall | 8 | 0.58 | 0.75 | 0.38 |
| hard | 8 | 0.58 | 0.75 | 0.38 |
| escaped_bug | 8 | 0.58 | 0.75 | 0.38 |

Total cost $0.0000 (mean $0.0000/trial); tokens 849730 in / 68332 out; mean 44.1s and 11.8 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 14 (wrong: 0). Formally proven final designs: 15/24 checked. Valid agent-written regression tests: 0. Guard rejections: 14. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| d01_skid_buffer | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d02_credit_flow | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d03_warp_sched | hard | escaped_bug | 2/3 | 1.00 | 0.00 |
| d04_secded | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d05_scoreboard | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d06_plru4 | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
| d07_fifo_handshake | hard | escaped_bug | 2/3 | 1.00 | 0.00 |
| d08_axi_wrap | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
