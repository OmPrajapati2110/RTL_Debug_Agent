# Run 20261209-140305-1e0c3f

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was lost credit returns when send and credit_return were asserted together: send took priority, so the counter slowly undercounted available buffers. Updated the counter to account for both events, with simultaneous send/return netting to zero. Existing simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1218}

**Steps:** 8  **Tokens:** 24865 in / 759 out  **Cost:** $0.0029  **Elapsed:** 12.9s  **Sessions:** 1
