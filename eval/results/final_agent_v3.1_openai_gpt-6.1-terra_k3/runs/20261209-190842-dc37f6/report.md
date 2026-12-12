# Run 20261209-190842-dc37f6

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed full assertion to occur at four entries instead of three. FIFO testbench PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 16160 in / 655 out  **Cost:** $0.0194  **Elapsed:** 19.8s  **Sessions:** 1
