# Run 20261209-203732-278996

**Request:** Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.

**Status:** fixed

**Summary:** AXI-stream skid buffer had bug where parked beats were output using current input data instead of stored skid_data when downstream applied backpressure. Fixed by modifying the always block to output skid_data on beat acceptance. Simulation PASSED, formal PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/skid_buffer.v", "bytes": 1735}

**Steps:** 12  **Tokens:** 67819 in / 19659 out  **Cost:** $0.0000  **Elapsed:** 313.4s  **Sessions:** 1
