# Run 20261209-193630-4f1a1c

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed the FIFO full threshold from count 3 to 4, allowing the fourth word to be stored. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 17406 in / 688 out  **Cost:** $0.0417  **Elapsed:** 10.7s  **Sessions:** 1
