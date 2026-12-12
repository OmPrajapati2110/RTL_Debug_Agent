# Run 20261209-193237-69215e

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed skid-buffer corruption: draining a parked beat now loads skid_data rather than the changing in_data bus. Unit simulation PASSED; regression failed on original and PASSED after fix; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1687}

**Steps:** 7  **Tokens:** 31383 in / 1504 out  **Cost:** $0.0778  **Elapsed:** 17.0s  **Sessions:** 1
