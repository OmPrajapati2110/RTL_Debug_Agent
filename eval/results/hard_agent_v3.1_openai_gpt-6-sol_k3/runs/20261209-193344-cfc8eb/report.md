# Run 20261209-193344-cfc8eb

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** At full occupancy, the FIFO asserted in_ready during a simultaneous output transfer but did not write the accepted input, losing the word. Changed push to use in_valid && in_ready. The unit test passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 23579 in / 783 out  **Cost:** $0.0550  **Elapsed:** 13.5s  **Sessions:** 1
