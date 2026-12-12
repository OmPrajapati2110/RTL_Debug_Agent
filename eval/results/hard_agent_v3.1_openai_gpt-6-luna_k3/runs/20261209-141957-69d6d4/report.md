# Run 20261209-141957-69d6d4

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the skid-drain path was assigning out_data from live in_data instead of the saved skid_data. Updated the assignment so the parked beat is emitted intact and in order. The unit simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 6  **Tokens:** 25050 in / 878 out  **Cost:** $0.0029  **Elapsed:** 10.6s  **Sessions:** 1
