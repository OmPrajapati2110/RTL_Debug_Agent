# Run 20261209-183928-a3442d

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Corrected FIFO push logic to allow simultaneous push/pop when full, fixing data loss under heavy traffic.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1430}

**Steps:** 10  **Tokens:** 27665 in / 1554 out  **Cost:** $0.0000  **Elapsed:** 26.3s  **Sessions:** 1
