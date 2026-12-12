# Run 20261209-193237-693511

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Simultaneous send and credit return previously decremented credits, slowly losing available bandwidth. Updated the counter to hold steady when both occur. Unit simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1057}

**Steps:** 6  **Tokens:** 19168 in / 643 out  **Cost:** $0.0448  **Elapsed:** 11.8s  **Sessions:** 1
