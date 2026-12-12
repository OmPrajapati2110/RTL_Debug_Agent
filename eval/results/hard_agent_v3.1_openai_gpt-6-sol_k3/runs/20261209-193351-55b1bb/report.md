# Run 20261209-193351-55b1bb

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed a dropped-word bug when the FIFO is full: in_ready advertised acceptance during a simultaneous output transfer, but push ignored that handshake. Changed push to in_valid && in_ready. The existing unit simulation passes, and all formal properties are PROVEN. An optional added regression test did not pass on either version and is not validated.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 11  **Tokens:** 66146 in / 3888 out  **Cost:** $0.1712  **Elapsed:** 32.6s  **Sessions:** 1
