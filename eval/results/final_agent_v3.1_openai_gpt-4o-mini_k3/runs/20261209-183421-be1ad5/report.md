# Run 20261209-183421-be1ad5

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO was incorrectly reporting full at count 3 instead of count 4. The condition for the full signal has been updated to reflect the correct behavior.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 959}

**Steps:** 8  **Tokens:** 22060 in / 1074 out  **Cost:** $0.0040  **Elapsed:** 20.8s  **Sessions:** 1
