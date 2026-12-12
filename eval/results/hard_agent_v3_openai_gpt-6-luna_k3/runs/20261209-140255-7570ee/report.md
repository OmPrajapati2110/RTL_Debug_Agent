# Run 20261209-140255-7570ee

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was the skid-drain path loading out_data from live in_data rather than the saved skid_data. Updated that assignment. The unit simulation reports TEST PASSED, lint is clean, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 6  **Tokens:** 24515 in / 873 out  **Cost:** $0.0029  **Elapsed:** 11.1s  **Sessions:** 1
