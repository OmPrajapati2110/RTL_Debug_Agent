# Run 20261209-182357-34d372

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The credit counting logic was fixed to handle simultaneous send and credit return correctly. The simulation and formal verification passed after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1075}
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1207}

**Steps:** 12  **Tokens:** 39621 in / 1437 out  **Cost:** $0.0068  **Elapsed:** 29.4s  **Sessions:** 1
