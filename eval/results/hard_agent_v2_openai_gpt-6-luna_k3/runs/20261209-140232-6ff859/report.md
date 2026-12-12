# Run 20261209-140232-6ff859

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the FIFO was full and out_ready was asserted, in_ready advertised acceptance, but push was gated by !full. Thus a simultaneous dequeue/handshake silently discarded the incoming word. Changed push to in_valid && in_ready. The FIFO unit test still reports TEST PASSED, and RTL lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 5  **Tokens:** 12000 in / 750 out  **Cost:** $0.0016  **Elapsed:** 9.3s  **Sessions:** 1
