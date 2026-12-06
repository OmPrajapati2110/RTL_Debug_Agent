# Run 20261202-232125-3f001c

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, so the fourth push was blocked. Updated the full comparison to count == 4. The provided FIFO testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 9743 in / 600 out  **Cost:** $0.0013  **Elapsed:** 6.9s  **Sessions:** 1
