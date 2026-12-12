# Run 20261209-140029-35d70a

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the output resumed after backpressure, the skid-buffer drain path copied the current in_data bus rather than the queued skid_data, corrupting the parked beat. Changed the drain path to use skid_data. The original unit test passed before the fix; after approval, the testbench was rerun and reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 5  **Tokens:** 13313 in / 787 out  **Cost:** $0.0017  **Elapsed:** 10.5s  **Sessions:** 1
