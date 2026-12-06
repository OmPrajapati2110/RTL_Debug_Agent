# Run 20261202-232124-6cc340

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, so the fourth push was ignored. Changed the full comparison to count 4. The testbench failed before the change and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 13322 in / 592 out  **Cost:** $0.0016  **Elapsed:** 7.7s  **Sessions:** 1
