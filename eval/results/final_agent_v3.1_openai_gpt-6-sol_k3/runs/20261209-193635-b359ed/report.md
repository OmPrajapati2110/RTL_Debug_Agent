# Run 20261209-193635-b359ed

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Full was asserted at count 3, blocking the fourth write. Changed the full threshold to 4. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 18408 in / 662 out  **Cost:** $0.0434  **Elapsed:** 11.6s  **Sessions:** 1
