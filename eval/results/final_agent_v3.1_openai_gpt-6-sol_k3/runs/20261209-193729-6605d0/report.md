# Run 20261209-193729-6605d0

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Changed in_ready to assert when the register is empty or downstream is ready. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 6  **Tokens:** 16214 in / 531 out  **Cost:** $0.0377  **Elapsed:** 9.8s  **Sessions:** 1
