# Run 20261108-160819-12e236

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The rise pulse was generated on falling edge due to incorrect logic: assign rise = ~sig & prev instead of sig & !prev. Fixed by correcting both assignments (rise = sig & !prev, fall = ~sig & prev). Testbench now passes.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 414}

**Steps:** 6  **Tokens:** 12047 in / 1057 out  **Cost:** $0.0000  **Elapsed:** 23.1s  **Sessions:** 1
