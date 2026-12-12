# Run 20261209-193237-d9bdef

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed rtl/skid_buffer.v: draining the skid register used live in_data instead of saved skid_data, corrupting beats after backpressure. Original unit test passes; new regression fails on original and passes after fix. Formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1687}

**Steps:** 7  **Tokens:** 31407 in / 1537 out  **Cost:** $0.0782  **Elapsed:** 16.6s  **Sessions:** 1
