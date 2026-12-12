# Run 20261209-140142-7098dc

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when draining a valid skid entry after backpressure, the output loaded the live in_data rather than the saved skid_data, corrupting the parked beat. Updated rtl/skid_buffer.v to load skid_data. The provided unit simulation reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 5  **Tokens:** 13329 in / 780 out  **Cost:** $0.0017  **Elapsed:** 9.5s  **Sessions:** 1
