# Run 20261209-183558-da4a7f

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** The pipeline register now correctly accepts new data when it is empty, fixing the throughput issue. The simulation has passed and formal verification has proven the properties hold.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 812}

**Steps:** 8  **Tokens:** 20511 in / 986 out  **Cost:** $0.0037  **Elapsed:** 21.7s  **Sessions:** 1
