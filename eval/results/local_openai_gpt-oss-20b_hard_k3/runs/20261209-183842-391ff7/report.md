# Run 20261209-183842-391ff7

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The FIFO missed writes when full but a word was popped in the same cycle. Updated push logic to use in_ready (in_valid && !full || out_ready). All tests and formal properties now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1347}

**Steps:** 9  **Tokens:** 20007 in / 1604 out  **Cost:** $0.0000  **Elapsed:** 26.1s  **Sessions:** 1
