# Run 20261209-140152-ad7fe4

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was send-priority credit accounting: when a send and credit_return occurred in the same cycle, the return was discarded. Sustained traffic therefore leaked credits until sending stopped. Updated the counter to account for both events together, preserving the 8-credit cap. The supplied simulation reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1354}

**Steps:** 5  **Tokens:** 10951 in / 684 out  **Cost:** $0.0014  **Elapsed:** 8.5s  **Sessions:** 1
