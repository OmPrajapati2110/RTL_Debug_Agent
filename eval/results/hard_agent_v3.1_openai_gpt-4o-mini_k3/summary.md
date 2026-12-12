# Evaluation: agent_v3 (openai / gpt-4o-mini)

k = 3, trials per case = 3, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@3 | pass^3 |
|---|---|---|---|---|
| overall | 8 | 0.29 | 0.62 | 0.12 |
| hard | 8 | 0.29 | 0.62 | 0.12 |
| escaped_bug | 8 | 0.29 | 0.62 | 0.12 |

Total cost $0.3645 (mean $0.0152/trial); tokens 2099102 in / 82794 out; mean 59.8s and 15.5 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 7 (wrong: 0). Formally proven final designs: 7/24 checked. Valid agent-written regression tests: 0. Guard rejections: 10. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| d01_skid_buffer | hard | escaped_bug | 3/3 | 1.00 | 1.00 |
| d02_credit_flow | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
| d03_warp_sched | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d04_secded | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d05_scoreboard | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
| d06_plru4 | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
| d07_fifo_handshake | hard | escaped_bug | 0/3 | 0.00 | 0.00 |
| d08_axi_wrap | hard | escaped_bug | 1/3 | 1.00 | 0.00 |
