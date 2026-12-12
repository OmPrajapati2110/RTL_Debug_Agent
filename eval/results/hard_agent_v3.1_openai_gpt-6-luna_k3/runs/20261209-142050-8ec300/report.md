# Run 20261209-142050-8ec300

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when full, in_ready asserted if out_ready was high, but push was gated by !full. Thus a simultaneous pop/push handshake accepted upstream data and discarded it. Changed push to in_valid && in_ready. The FIFO unit simulation passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1248}

**Steps:** 6  **Tokens:** 20502 in / 827 out  **Cost:** $0.0025  **Elapsed:** 10.8s  **Sessions:** 1
