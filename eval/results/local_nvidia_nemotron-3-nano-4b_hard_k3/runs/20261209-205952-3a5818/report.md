# Run 20261209-205952-3a5818

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The credit counter incorrectly decremented when both sending a flit and receiving a credit return occurred in the same cycle, causing credits to drop below 8 even though f_out correctly tracked buffer usage. This violated the property that credits are never lost or created (credits + f_out = 8). The fix: when both send==1 and credit_return==1, keep credits unchanged instead of decrementing them.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 821}

**Steps:** 13  **Tokens:** 71355 in / 27451 out  **Cost:** $0.0000  **Elapsed:** 437.2s  **Sessions:** 1
