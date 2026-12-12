# Run 20261209-190242-243ef1

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed skid-buffer drain to output the stored skid_data instead of the current in_data. The existing unit test passed but never filled the skid register; a new regression fails on the original design and passes on the fix. Unit simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1687}

**Steps:** 6  **Tokens:** 28042 in / 1642 out  **Cost:** $0.0363  **Elapsed:** 29.6s  **Sessions:** 1
