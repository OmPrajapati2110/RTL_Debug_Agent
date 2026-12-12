# Run 20261209-193237-aa9103

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed skid-buffer data corruption: when draining a parked beat, out_data incorrectly used live in_data instead of skid_data. The unit test and new backpressure regression pass; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1687}

**Steps:** 7  **Tokens:** 31445 in / 1546 out  **Cost:** $0.0784  **Elapsed:** 17.3s  **Sessions:** 1
