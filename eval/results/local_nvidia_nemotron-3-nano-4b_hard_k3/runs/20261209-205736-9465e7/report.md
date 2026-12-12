# Run 20261209-205736-9465e7

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed corrupted beats issue in AXI-stream skid buffer: the buffer served incorrect data during backpressure by using 'in_data' instead of parked 'skid_data'. Changed line 29 from out_data <= in_data; to out_data <= skid_data.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1327}

**Steps:** 12  **Tokens:** 58787 in / 8146 out  **Cost:** $0.0000  **Elapsed:** 135.3s  **Sessions:** 1
