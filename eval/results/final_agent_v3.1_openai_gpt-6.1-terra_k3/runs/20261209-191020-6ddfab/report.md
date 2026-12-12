# Run 20261209-191020-6ddfab

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Updated in_ready to assert when the register is empty or the downstream is ready. Simulation PASSED, formal properties PROVEN, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 5  **Tokens:** 14074 in / 555 out  **Cost:** $0.0168  **Elapsed:** 14.0s  **Sessions:** 1
