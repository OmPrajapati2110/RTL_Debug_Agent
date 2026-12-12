# Run 20261209-182925-a06e00

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Credit counter underflowed when a flit was sent and a credit_return occurred in the same cycle. Updated logic to keep credits unchanged when both events happen, preventing gradual bandwidth degradation.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1320}

**Steps:** 7  **Tokens:** 12892 in / 1001 out  **Cost:** $0.0000  **Elapsed:** 15.6s  **Sessions:** 1
