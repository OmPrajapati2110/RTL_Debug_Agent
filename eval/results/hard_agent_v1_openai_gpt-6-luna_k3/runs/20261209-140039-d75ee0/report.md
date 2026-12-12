# Run 20261209-140039-d75ee0

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was send-priority accounting: when send and credit_return were asserted together, the send decremented credits and discarded the return. Repeated simultaneous events caused gradual credit loss and eventual sender stall despite receiver frees. Updated the counter to account for both events (net zero when both occur). The existing credit counter test passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1106}

**Steps:** 5  **Tokens:** 10849 in / 640 out  **Cost:** $0.0014  **Elapsed:** 9.6s  **Sessions:** 1
