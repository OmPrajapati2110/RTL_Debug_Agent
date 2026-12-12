# Run 20261209-142008-16727c

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the credit counter prioritized send over credit_return, dropping returns whenever both happened in one cycle. This caused credits to leak over long runs until transmission stalled. Updated the counter so simultaneous send and return cancel, while single events adjust credits appropriately. The supplied simulation passes, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1206}

**Steps:** 6  **Tokens:** 16438 in / 679 out  **Cost:** $0.0020  **Elapsed:** 9.5s  **Sessions:** 1
