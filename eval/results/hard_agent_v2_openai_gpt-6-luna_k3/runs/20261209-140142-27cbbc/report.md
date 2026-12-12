# Run 20261209-140142-27cbbc

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the skid-drain payload bug: when the output became available, the buffer loaded live in_data rather than the saved skid_data. Updated rtl/skid_buffer.v to drain the stored beat. The unit testbench simulation reports TEST PASSED after the change; its existing coverage does not directly exercise a changed input bus while draining the skid slot.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 5  **Tokens:** 13335 in / 796 out  **Cost:** $0.0017  **Elapsed:** 9.7s  **Sessions:** 1
