# Run 20261209-140227-f91fe3

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the FIFO was full and out_ready was asserted, in_ready indicated that an input could be accepted, but push was gated by !full. Thus simultaneous dequeue/enqueue dropped the accepted word. Changed push to use in_valid && in_ready. The FIFO testbench passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 5  **Tokens:** 11937 in / 733 out  **Cost:** $0.0016  **Elapsed:** 8.8s  **Sessions:** 1
