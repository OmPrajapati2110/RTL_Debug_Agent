# Run 20261202-232454-ef8e01

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, so its fourth push was blocked. Changed the full comparison to count == 4, matching the four-entry capacity. The FIFO testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 9749 in / 611 out  **Cost:** $0.0013  **Elapsed:** 7.0s  **Sessions:** 1
