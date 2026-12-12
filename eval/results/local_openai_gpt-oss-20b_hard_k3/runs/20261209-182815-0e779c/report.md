# Run 20261209-182815-0e779c

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Corrupted beats were due to assigning in_data instead of skid_data when sending the parked beat. Updated out_data assignment to use skid_data.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1716}

**Steps:** 10  **Tokens:** 25712 in / 1051 out  **Cost:** $0.0000  **Elapsed:** 17.8s  **Sessions:** 1
