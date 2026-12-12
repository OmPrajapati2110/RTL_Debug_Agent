# Run 20261209-190846-5a2675

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Changed the full threshold from count 3 to count 4, allowing the fourth word to be stored. Testbench PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 15612 in / 672 out  **Cost:** $0.0190  **Elapsed:** 16.7s  **Sessions:** 1
