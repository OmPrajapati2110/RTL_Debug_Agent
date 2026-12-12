# Run 20261209-140115-3f4c6f

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when full, in_ready permits an enqueue if out_ready is asserted, but push was defined as in_valid && !full. Thus the upstream handshake completed while the FIFO dropped the word during simultaneous full dequeue/enqueue. Changed push to in_valid && in_ready. The provided FIFO testbench reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1419}

**Steps:** 7  **Tokens:** 14197 in / 752 out  **Cost:** $0.0018  **Elapsed:** 11.7s  **Sessions:** 1
