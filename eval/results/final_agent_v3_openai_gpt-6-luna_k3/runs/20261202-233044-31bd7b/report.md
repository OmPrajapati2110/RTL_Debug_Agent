# Run 20261202-233044-31bd7b

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause was in_ready being tied directly to out_ready. An empty register therefore appeared not ready and could not capture data. Updated it to assert when the register is empty or its current output is being accepted. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 6  **Tokens:** 16209 in / 572 out  **Cost:** $0.0019  **Elapsed:** 9.3s  **Sessions:** 1
