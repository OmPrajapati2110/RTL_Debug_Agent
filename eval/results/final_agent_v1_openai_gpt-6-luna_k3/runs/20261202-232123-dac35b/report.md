# Run 20261202-232123-dac35b

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, so it rejected the fourth push. Changed the full comparison to count == 4. The provided simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 11081 in / 619 out  **Cost:** $0.0014  **Elapsed:** 6.8s  **Sessions:** 1
