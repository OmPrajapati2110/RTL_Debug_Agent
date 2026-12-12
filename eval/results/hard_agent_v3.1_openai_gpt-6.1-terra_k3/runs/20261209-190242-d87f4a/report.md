# Run 20261209-190242-d87f4a

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Simultaneous sends and credit returns dropped the return, gradually losing credits. Updated the counter to hold its value when both occur. The existing unit test passes, the new regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1057}

**Steps:** 7  **Tokens:** 25582 in / 1463 out  **Cost:** $0.0329  **Elapsed:** 29.3s  **Sessions:** 1
