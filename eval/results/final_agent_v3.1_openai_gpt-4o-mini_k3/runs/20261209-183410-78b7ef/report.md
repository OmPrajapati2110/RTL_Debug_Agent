# Run 20261209-183410-78b7ef

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO reported full too early due to incorrect condition (count == 3). Updated to (count == 4). Formal verification proved all properties hold.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 9  **Tokens:** 25379 in / 903 out  **Cost:** $0.0043  **Elapsed:** 18.8s  **Sessions:** 1
