# Run 20261209-140029-d6d612

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The skid refill path loaded the current in_data rather than the saved skid_data when moving a parked beat into the output register. Updated rtl/skid_buffer.v to load skid_data. The provided unit testbench passed before and after the fix; it does not exercise queued-beat refill, so the reported corruption mechanism is addressed but not directly covered by this test.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 5  **Tokens:** 13327 in / 798 out  **Cost:** $0.0017  **Elapsed:** 10.7s  **Sessions:** 1
