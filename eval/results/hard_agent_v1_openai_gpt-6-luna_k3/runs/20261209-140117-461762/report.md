# Run 20261209-140117-461762

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the FIFO was full and out_ready was asserted, in_ready indicated the input would be accepted, but push was gated by !full. Thus a simultaneous full FIFO pop/input handshake incremented count correctly without writing the incoming data. Changed push to in_valid && in_ready, which writes on every advertised handshake. The FIFO unit test passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 14419 in / 707 out  **Cost:** $0.0018  **Elapsed:** 12.0s  **Sessions:** 1
