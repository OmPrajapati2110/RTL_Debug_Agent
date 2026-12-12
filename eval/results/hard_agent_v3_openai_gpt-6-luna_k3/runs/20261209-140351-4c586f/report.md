# Run 20261209-140351-4c586f

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when full, in_ready permits a new word if out_ready is asserted, but push was gated by !full rather than by in_valid && in_ready. During a full simultaneous dequeue/enqueue, the FIFO acknowledged the input and popped the old word but never stored the new word. Changed push to use the valid/ready handshake. The FIFO unit simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 21780 in / 834 out  **Cost:** $0.0026  **Elapsed:** 11.5s  **Sessions:** 1
