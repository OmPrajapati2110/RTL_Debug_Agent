# Run 20261209-182331-3d9640

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The design was modified to correctly output parked data during backpressure. Simulation and formal verification passed.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1337}

**Steps:** 9  **Tokens:** 31928 in / 1239 out  **Cost:** $0.0055  **Elapsed:** 25.7s  **Sessions:** 1
