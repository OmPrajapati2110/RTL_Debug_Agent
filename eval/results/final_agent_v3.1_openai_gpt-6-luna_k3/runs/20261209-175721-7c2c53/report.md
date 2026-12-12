# Run 20261209-175721-7c2c53

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause: in_ready was tied directly to out_ready, so an empty register could not accept input while the downstream was not ready. Changed it to ~out_valid | out_ready, allowing acceptance when empty or when the current item is consumed. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 726}

**Steps:** 6  **Tokens:** 16668 in / 623 out  **Cost:** $0.0020  **Elapsed:** 9.0s  **Sessions:** 1
