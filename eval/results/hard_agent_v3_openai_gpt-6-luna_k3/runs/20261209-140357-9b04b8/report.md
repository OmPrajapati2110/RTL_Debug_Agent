# Run 20261209-140357-9b04b8

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was a mismatch between advertised readiness and the internal write enable: when full with out_ready high, in_ready allowed a handshake but push was suppressed by !full, dropping the accepted word. Changed push to use in_valid && in_ready. The FIFO unit test passes and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 20833 in / 817 out  **Cost:** $0.0025  **Elapsed:** 11.9s  **Sessions:** 1
