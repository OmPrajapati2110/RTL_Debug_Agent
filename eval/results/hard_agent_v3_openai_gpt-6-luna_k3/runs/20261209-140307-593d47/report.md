# Run 20261209-140307-593d47

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found that the credit counter gave send priority over credit_return, silently discarding returns during simultaneous send/return cycles. This causes the credit count to drain under sustained traffic despite receiver buffers being freed. Updated the counter to apply the net effect of both events. The existing testbench passes, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1281}

**Steps:** 6  **Tokens:** 19851 in / 764 out  **Cost:** $0.0024  **Elapsed:** 10.3s  **Sessions:** 1
