# Run 20261202-232956-3ab78b

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, preventing the fourth word from being written. Changed the full comparison to count == 4. The self-checking simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 21119 in / 745 out  **Cost:** $0.0025  **Elapsed:** 10.3s  **Sessions:** 1
