# Run 20261209-182909-610ec3

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed credit counter to correctly handle simultaneous send and credit return, preventing drift in long runs.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1312}

**Steps:** 9  **Tokens:** 15928 in / 1003 out  **Cost:** $0.0000  **Elapsed:** 16.1s  **Sessions:** 1
