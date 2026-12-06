# Run 20261202-232451-20f0ee

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, preventing the fourth word from being accepted. Updated the full comparison to count == 4. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 9731 in / 593 out  **Cost:** $0.0013  **Elapsed:** 6.8s  **Sessions:** 1
