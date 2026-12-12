# Run 20261209-182331-e8c4a8

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The skid buffer was incorrectly assigning out_data during backpressure conditions, leading to corruption. Fixed by using skid_data instead of in_data.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1316}

**Steps:** 9  **Tokens:** 30632 in / 1311 out  **Cost:** $0.0054  **Elapsed:** 26.0s  **Sessions:** 1
