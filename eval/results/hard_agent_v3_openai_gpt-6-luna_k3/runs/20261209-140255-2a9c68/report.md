# Run 20261209-140255-2a9c68

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found that skid_buffer drained its parked beat using live in_data rather than skid_data, so downstream backpressure followed by draining could corrupt the beat. Updated rtl/skid_buffer.v to load the stored skid_data. Unit simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1688}

**Steps:** 7  **Tokens:** 28709 in / 841 out  **Cost:** $0.0033  **Elapsed:** 11.9s  **Sessions:** 1
