# Run 20261209-182331-3f9f51

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed output assignment issue in skid_buffer to correctly handle backpressure.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1723}

**Steps:** 9  **Tokens:** 31051 in / 1434 out  **Cost:** $0.0055  **Elapsed:** 28.1s  **Sessions:** 1
