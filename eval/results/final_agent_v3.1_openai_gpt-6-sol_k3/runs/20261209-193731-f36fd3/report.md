# Run 20261209-193731-f36fd3

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Changed input readiness to assert when the register is empty or downstream is ready. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 6  **Tokens:** 16212 in / 534 out  **Cost:** $0.0378  **Elapsed:** 9.2s  **Sessions:** 1
