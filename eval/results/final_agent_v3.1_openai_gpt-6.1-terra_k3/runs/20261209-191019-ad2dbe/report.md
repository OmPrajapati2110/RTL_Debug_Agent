# Run 20261209-191019-ad2dbe

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Changed in_ready to assert when the register is empty or downstream is ready. Simulation passed and formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 726}

**Steps:** 5  **Tokens:** 14193 in / 531 out  **Cost:** $0.0168  **Elapsed:** 14.1s  **Sessions:** 1
