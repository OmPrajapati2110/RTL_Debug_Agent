# Evaluation: agent_v3 (openai / gpt-6-luna)

k = 1, trials per case = 1, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@1 | pass^1 |
|---|---|---|---|---|
| overall | 4 | 1.00 | 1.00 | 1.00 |
| dev | 4 | 1.00 | 1.00 | 1.00 |
| ordinary | 4 | 1.00 | 1.00 | 1.00 |

Total cost $0.0081 (mean $0.0020/trial); tokens 68573 in / 2564 out; mean 10.7s and 6.0 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 4 (wrong: 0). Formally proven final designs: 4/4 checked. Valid agent-written regression tests: 0. Guard rejections: 0. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| c01_bcd_counter | dev | ordinary | 1/1 | 1.00 | 1.00 |
| c19_sync_fifo | dev | ordinary | 1/1 | 1.00 | 1.00 |
| c22_bin2bcd | dev | ordinary | 1/1 | 1.00 | 1.00 |
| c26_valid_ready | dev | ordinary | 1/1 | 1.00 | 1.00 |
