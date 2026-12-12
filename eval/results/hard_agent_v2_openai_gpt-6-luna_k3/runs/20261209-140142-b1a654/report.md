# Run 20261209-140142-b1a654

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when the output became available, a parked beat was emitted from live in_data instead of skid_data, so the accepted beat could be replaced by unrelated input data. Updated rtl/skid_buffer.v to load the parked beat from skid_data. The provided unit test passes after the change, and RTL lint reports no errors. The unit test does not cover a new beat accepted behind a stalled output, so the original failure scenario was identified by RTL inspection.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 6  **Tokens:** 16770 in / 840 out  **Cost:** $0.0021  **Elapsed:** 10.0s  **Sessions:** 1
