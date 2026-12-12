# Run 20261210-044712-5f075d

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Bug: The full signal was incorrectly set to trigger at count==3 instead of count==4 for a 4-entry FIFO. This caused the 4th push to be blocked prematurely (do_push = push && !full), resulting in only 3 entries being stored and the FIFO dropping the 4th word. Fix: Changed line 27 from `assign full = (count == 3'd3);` to `assign full = (count == 3'd4);`. Simulation now passes and formal verification proves all properties.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 927}

**Steps:** 11  **Tokens:** 42801 in / 4572 out  **Cost:** $0.0000  **Elapsed:** 91.1s  **Sessions:** 1
