# Run 20261209-142059-7e9f4e

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: in_ready permits a new word when the FIFO is full if out_ready is asserted, but push used in_valid && !full. Thus a simultaneous full-queue dequeue/enqueue was acknowledged upstream but not written. Changed push to in_valid && in_ready. The FIFO unit simulation passes; formal properties are PROVEN; lint is clean.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 21852 in / 833 out  **Cost:** $0.0026  **Elapsed:** 11.0s  **Sessions:** 1
