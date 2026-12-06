# Run 20261202-232956-846419

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, suppressing the fourth push. Updated the full comparison to count == 4. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 18931 in / 711 out  **Cost:** $0.0022  **Elapsed:** 9.6s  **Sessions:** 1
