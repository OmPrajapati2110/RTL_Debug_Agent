# Run 20261202-231714-866a3a

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, preventing the fourth word from being written. Changed the full comparison to count == 4. The FIFO testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 18341 in / 697 out  **Cost:** $0.0022  **Elapsed:** 11.9s  **Sessions:** 1
