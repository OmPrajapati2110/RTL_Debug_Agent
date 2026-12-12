# Run 20261209-193635-84623f

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Corrected FIFO full detection from count 3 to count 4, allowing the fourth word to be stored. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 16982 in / 680 out  **Cost:** $0.0408  **Elapsed:** 11.3s  **Sessions:** 1
