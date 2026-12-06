# Run 20261202-232951-ae3e0a

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO asserted full at count 3, so its fourth push was blocked. Changed the full comparison to count == 4. The self-checking simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 928}

**Steps:** 6  **Tokens:** 18881 in / 700 out  **Cost:** $0.0022  **Elapsed:** 9.6s  **Sessions:** 1
