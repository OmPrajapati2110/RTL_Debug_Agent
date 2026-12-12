# Run 20261209-205653-be2f3d

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Identified that the skid buffer incorrectly outputs new input data instead of parked beat data when output stall occurs. Changed output to skid_data in line 29. Formal proof passes for all properties, simulation PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1750}

**Steps:** 9  **Tokens:** 30680 in / 2492 out  **Cost:** $0.0000  **Elapsed:** 42.5s  **Sessions:** 1
