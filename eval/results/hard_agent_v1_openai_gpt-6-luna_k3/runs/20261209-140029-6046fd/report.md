# Run 20261209-140029-6046fd

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The sender prioritized send over credit_return, discarding returns whenever both occurred together. This leaked credits during sustained traffic and could eventually stall sending. Updated the counter so simultaneous send/return cancel each other. The provided simulation reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1180}

**Steps:** 5  **Tokens:** 10553 in / 600 out  **Cost:** $0.0014  **Elapsed:** 8.5s  **Sessions:** 1
