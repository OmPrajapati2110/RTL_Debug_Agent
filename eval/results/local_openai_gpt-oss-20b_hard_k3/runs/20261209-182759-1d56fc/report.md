# Run 20261209-182759-1d56fc

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Replaced out_data assignment when skid_valid with skid_data, fixing corrupted beats. Simulation and formal proofs now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1710}

**Steps:** 10  **Tokens:** 21694 in / 969 out  **Cost:** $0.0000  **Elapsed:** 15.8s  **Sessions:** 1
