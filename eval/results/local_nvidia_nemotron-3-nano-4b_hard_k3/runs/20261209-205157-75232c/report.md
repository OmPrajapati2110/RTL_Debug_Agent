# Run 20261209-205157-75232c

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed bug in skid_buffer where parked beat data was incorrectly assigned to out_data instead of skid_data when output register became ready. This caused corrupted beats under backpressure conditions. Both simulation and formal verification now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1737}

**Steps:** 14  **Tokens:** 70929 in / 18119 out  **Cost:** $0.0000  **Elapsed:** 295.9s  **Sessions:** 1
