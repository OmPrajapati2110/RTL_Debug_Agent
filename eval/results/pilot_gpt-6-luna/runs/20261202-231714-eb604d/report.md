# Run 20261202-231714-eb604d

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause was in_ready being tied directly to out_ready, preventing an empty register from accepting data when the downstream was not ready. Changed it to ~out_valid | out_ready. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 726}

**Steps:** 6  **Tokens:** 16555 in / 611 out  **Cost:** $0.0020  **Elapsed:** 10.3s  **Sessions:** 1
