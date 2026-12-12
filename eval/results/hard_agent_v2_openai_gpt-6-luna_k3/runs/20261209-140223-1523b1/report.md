# Run 20261209-140223-1523b1

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found that when full, in_ready correctly asserted if out_ready was high, but push was separately gated by !full. Thus a simultaneous accepted input/output handshake discarded the input word. Changed push to in_valid && in_ready. The existing FIFO testbench passes after the patch.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1259}

**Steps:** 5  **Tokens:** 11645 in / 707 out  **Cost:** $0.0015  **Elapsed:** 9.9s  **Sessions:** 1
