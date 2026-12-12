# Run 20261209-141957-ab80ff

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the skid-drain bug: when the output became available, the design loaded live in_data instead of the saved skid_data. Updated rtl/skid_buffer.v to transfer the parked beat. The unit simulation reports TEST PASSED and formal properties report PROVEN. Note: the existing unit test passes even on the original design, so it does not exercise a queued beat while input data changes.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 6  **Tokens:** 22279 in / 883 out  **Cost:** $0.0027  **Elapsed:** 12.9s  **Sessions:** 1
