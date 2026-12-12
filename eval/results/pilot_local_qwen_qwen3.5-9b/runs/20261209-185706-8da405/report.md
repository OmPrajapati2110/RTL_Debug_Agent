# Run 20261209-185706-8da405

**Request:** Our 4-entry FIFO reports full too early and drops the fourth word. Please find and fix the bug.

**Status:** fixed

**Summary:** Bug: full signal was set to count==3, but for a 4-entry FIFO it should be count==4. This caused the FIFO to report full one entry too early, dropping the 4th word. Fix: Changed assign full = (count == 3'd3) to assign full = (count == 3'd4) in rtl/fifo4.v. Verified by simulation (PASSED) and formal proof (PROVEN).

**Approved writes:**
- {"ok": true, "path": "rtl/fifo4.v", "bytes": 927}

**Steps:** 12  **Tokens:** 52759 in / 10639 out  **Cost:** $0.0000  **Elapsed:** 206.4s  **Sessions:** 1
