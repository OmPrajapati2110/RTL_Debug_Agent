# Run 20261209-140119-f3e189

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when full, in_ready is asserted if out_ready is high, allowing a simultaneous enqueue/dequeue handshake. But push was gated by !full, so the FIFO discarded the accepted input word while advancing the read pointer. Changed push to in_valid && in_ready. The existing FIFO testbench passes after the fix.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 5  **Tokens:** 11921 in / 719 out  **Cost:** $0.0016  **Elapsed:** 9.7s  **Sessions:** 1
