# Run 20261209-203521-e9fc6d

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** FIFO4 bug: overreported full at count==3 instead of 4. Fixed by changing full assignment from (count == 3'd3) to (count == 3'd4). Verified by simulation PASSED and formal proof PROVEN against all input sequences.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 932}

**Steps:** 12  **Tokens:** 57545 in / 7836 out  **Cost:** $0.0000  **Elapsed:** 130.0s  **Sessions:** 1
