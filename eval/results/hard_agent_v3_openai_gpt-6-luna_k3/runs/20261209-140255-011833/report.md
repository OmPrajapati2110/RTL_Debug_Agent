# Run 20261209-140255-011833

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the skid-drain bug: when the output became available, the buffer loaded live in_data instead of the saved skid_data, corrupting the parked beat. Updated rtl/skid_buffer.v to load skid_data. The unit simulation reports TEST PASSED, formal reports PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 6  **Tokens:** 24493 in / 882 out  **Cost:** $0.0029  **Elapsed:** 11.1s  **Sessions:** 1
