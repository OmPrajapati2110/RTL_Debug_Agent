# Run 20261209-141957-0249dc

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the sequential priority chain spent a credit whenever send was asserted and ignored a simultaneous credit_return. Under sustained traffic, each concurrent return was lost, gradually draining credits and eventually stopping sends. Updated the counter so simultaneous send/return events cancel, while preserving the full-credit cap. The supplied simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1207}

**Steps:** 7  **Tokens:** 23102 in / 751 out  **Cost:** $0.0027  **Elapsed:** 11.5s  **Sessions:** 1
