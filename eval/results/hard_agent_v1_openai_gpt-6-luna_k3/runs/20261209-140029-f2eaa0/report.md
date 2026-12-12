# Run 20261209-140029-f2eaa0

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the refill-path bug: when a parked beat was moved into the output register, out_data was assigned from the live in_data rather than skid_data. Updated the design to emit the saved beat. The available unit testbench passed before and after the fix; it does not exercise the corrupting queued-beat scenario, so the full-chip backpressure scenario was not independently reproduced here.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1687}

**Steps:** 5  **Tokens:** 13319 in / 794 out  **Cost:** $0.0017  **Elapsed:** 10.0s  **Sessions:** 1
