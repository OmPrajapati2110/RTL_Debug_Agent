# Run 20261209-182833-6373ff

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Credit counter incorrectly ignored credit returns that occurred in the same cycle as a send, causing credits to drift down and eventually stop transmission. The patch now computes the net credit change (subtract on send, add on return) and clamps the result to the 0‑8 range, allowing returns even when sending.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1314}
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1304}
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1259}

**Steps:** 11  **Tokens:** 27301 in / 2339 out  **Cost:** $0.0000  **Elapsed:** 35.2s  **Sessions:** 1
