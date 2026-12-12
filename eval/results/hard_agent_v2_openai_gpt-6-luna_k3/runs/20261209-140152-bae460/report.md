# Run 20261209-140152-bae460

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found that send had priority over credit_return, dropping every return coincident with a send. Replaced priority logic with explicit event accounting: simultaneous send and return cancel, while single events update credits subject to the 8-credit cap. The provided testbench passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1207}

**Steps:** 6  **Tokens:** 13057 in / 607 out  **Cost:** $0.0016  **Elapsed:** 9.0s  **Sessions:** 1
