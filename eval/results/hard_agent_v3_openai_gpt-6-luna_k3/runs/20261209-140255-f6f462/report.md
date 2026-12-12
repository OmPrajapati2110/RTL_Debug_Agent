# Run 20261209-140255-f6f462

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The counter discarded credit returns whenever a flit was sent in the same cycle. That silently leaked credits under sustained traffic and eventually stalled the sender despite receiver buffer availability. Updated the counter to apply the net effect of send and return events, preserving the credit count when both occur. The existing simulation passes, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1197}

**Steps:** 6  **Tokens:** 19846 in / 766 out  **Cost:** $0.0024  **Elapsed:** 10.0s  **Sessions:** 1
