# Run 20261209-193254-2664b2

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Simultaneous sends and credit returns previously decremented the counter, permanently losing credits. Updated the counter to hold steady on simultaneous events. Unit simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1057}

**Steps:** 6  **Tokens:** 19167 in / 645 out  **Cost:** $0.0448  **Elapsed:** 11.7s  **Sessions:** 1
