# Run 20261209-190448-0b17c8

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed FIFO push to follow in_valid && in_ready. Previously a full FIFO advertised readiness during a simultaneous pop but discarded the accepted input. Original unit test passes; new full-exchange regression fails on the original and passes on the fix; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1179}

**Steps:** 6  **Tokens:** 27000 in / 1661 out  **Cost:** $0.0353  **Elapsed:** 30.3s  **Sessions:** 1
