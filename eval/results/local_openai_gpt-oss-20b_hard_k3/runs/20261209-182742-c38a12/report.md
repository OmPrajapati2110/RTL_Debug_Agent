# Run 20261209-182742-c38a12

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Corrected skid buffer to output the parked data instead of the incoming data when the skid register is valid. Unit test passes; formal properties verified.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1705}

**Steps:** 10  **Tokens:** 21706 in / 1000 out  **Cost:** $0.0000  **Elapsed:** 16.7s  **Sessions:** 1
