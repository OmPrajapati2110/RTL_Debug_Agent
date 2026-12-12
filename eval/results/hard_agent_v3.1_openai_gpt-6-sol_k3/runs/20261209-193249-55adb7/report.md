# Run 20261209-193249-55adb7

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Simultaneous sends and credit returns discarded the returned credit, eventually stalling transmission. Updated the counter to leave credits unchanged when both occur. Original unit test and new regression pass; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1057}

**Steps:** 7  **Tokens:** 25065 in / 1242 out  **Cost:** $0.0625  **Elapsed:** 16.1s  **Sessions:** 1
