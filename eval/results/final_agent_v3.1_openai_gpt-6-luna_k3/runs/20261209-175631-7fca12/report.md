# Run 20261209-175631-7fca12

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The full flag incorrectly asserted at count 3, making the FIFO reject its fourth word. Changed the comparator to assert full at count 4. The FIFO testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 19251 in / 710 out  **Cost:** $0.0023  **Elapsed:** 10.3s  **Sessions:** 1
