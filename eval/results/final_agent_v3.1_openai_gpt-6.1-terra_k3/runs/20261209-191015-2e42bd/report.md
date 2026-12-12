# Run 20261209-191015-2e42bd

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Changed in_ready to assert when the register is empty or the downstream is ready. Testbench PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 5  **Tokens:** 14176 in / 541 out  **Cost:** $0.0169  **Elapsed:** 13.4s  **Sessions:** 1
