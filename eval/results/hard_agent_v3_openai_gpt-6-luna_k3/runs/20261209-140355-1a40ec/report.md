# Run 20261209-140355-1a40ec

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the FIFO was full and out_ready asserted, in_ready correctly advertised acceptance, but push was gated by !full and discarded the input despite a valid/ready handshake. Changed push to use in_ready, allowing simultaneous dequeue and enqueue. The unit test passes; lint is clean; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 7  **Tokens:** 27585 in / 838 out  **Cost:** $0.0032  **Elapsed:** 13.0s  **Sessions:** 1
