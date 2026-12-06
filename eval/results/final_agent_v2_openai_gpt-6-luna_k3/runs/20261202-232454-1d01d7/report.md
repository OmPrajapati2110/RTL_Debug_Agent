# Run 20261202-232454-1d01d7

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full when count was 3, preventing the fourth word from being written. Updated the full comparison to count == 4. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 9747 in / 602 out  **Cost:** $0.0013  **Elapsed:** 7.5s  **Sessions:** 1
