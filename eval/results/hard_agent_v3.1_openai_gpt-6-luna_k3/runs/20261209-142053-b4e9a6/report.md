# Run 20261209-142053-b4e9a6

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when FIFO count was 8, in_ready correctly asserted if out_ready was high, but push was gated by !full. Thus an advertised simultaneous enqueue/dequeue handshake discarded the incoming word. Changed push to in_valid && in_ready. Existing unit test PASSED; new full-exchange regression fails on the original and PASSES on the fix; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 7  **Tokens:** 28575 in / 1612 out  **Cost:** $0.0037  **Elapsed:** 16.3s  **Sessions:** 1
