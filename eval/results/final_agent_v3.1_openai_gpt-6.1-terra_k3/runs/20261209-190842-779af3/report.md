# Run 20261209-190842-779af3

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Changed the full threshold from count 3 to count 4 in rtl/fifo4.v. The FIFO simulation passed and the formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 5  **Tokens:** 15619 in / 672 out  **Cost:** $0.0190  **Elapsed:** 20.8s  **Sessions:** 1
