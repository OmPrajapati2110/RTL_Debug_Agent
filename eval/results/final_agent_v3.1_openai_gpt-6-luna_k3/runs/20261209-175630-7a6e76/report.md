# Run 20261209-175630-7a6e76

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: full asserted at count 3, preventing the fourth word from being accepted. Updated the full comparison to count == 4. The FIFO simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 18658 in / 703 out  **Cost:** $0.0022  **Elapsed:** 10.3s  **Sessions:** 1
