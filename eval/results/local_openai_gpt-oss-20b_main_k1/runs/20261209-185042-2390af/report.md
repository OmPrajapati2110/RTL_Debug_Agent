# Run 20261209-185042-2390af

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Full flag incorrectly asserted when count==3, dropping the fourth word. Fixed by asserting full only at count==4.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 1079}

**Steps:** 12  **Tokens:** 27817 in / 1531 out  **Cost:** $0.0000  **Elapsed:** 25.6s  **Sessions:** 1
