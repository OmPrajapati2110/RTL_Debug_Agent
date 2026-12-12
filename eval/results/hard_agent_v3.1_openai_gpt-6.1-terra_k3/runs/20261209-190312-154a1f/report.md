# Run 20261209-190312-154a1f

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Simultaneous sends and credit returns lost the returned credit. Updated rtl/credit_tx.v so they cancel. The original unit test passes, a new overlap regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1057}

**Steps:** 7  **Tokens:** 25174 in / 1247 out  **Cost:** $0.0314  **Elapsed:** 24.9s  **Sessions:** 1
