# Run 20261209-193727-c46a0a

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Fixed input readiness to assert when the pipeline register is empty or the downstream is ready. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 6  **Tokens:** 16215 in / 541 out  **Cost:** $0.0378  **Elapsed:** 10.8s  **Sessions:** 1
