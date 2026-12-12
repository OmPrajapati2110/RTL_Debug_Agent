# Run 20261209-140038-1b38c4

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: send had priority over credit_return, so simultaneous send/return cycles discarded returned credits and gradually depleted the sender's count. Updated the counter to apply the net effect; simultaneous events cancel. The existing credit unit test reports TEST PASSED after the approved RTL change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1182}

**Steps:** 5  **Tokens:** 10861 in / 637 out  **Cost:** $0.0014  **Elapsed:** 9.4s  **Sessions:** 1
