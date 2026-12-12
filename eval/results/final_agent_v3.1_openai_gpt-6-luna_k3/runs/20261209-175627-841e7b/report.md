# Run 20261209-175627-841e7b

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, preventing the fourth entry from being written. Updated the full comparison to count == 4. The testbench reports TEST PASSED, lint passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 19260 in / 715 out  **Cost:** $0.0023  **Elapsed:** 10.6s  **Sessions:** 1
