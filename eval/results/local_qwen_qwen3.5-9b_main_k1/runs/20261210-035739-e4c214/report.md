# Run 20261210-035739-e4c214

**Request:** The serial-in shift register shifts the wrong way. Please fix it.

**Status:** fixed

**Summary:** The shift register was shifting in the wrong direction. The test expected new bits to enter at the MSB and shift toward LSB, but the original code shifted from LSB to MSB. Fixed by changing the assignment from {din, q[7:1]} to {q[6:0], din}. Both simulation and formal proof now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/shift_reg.v", "bytes": 376}

**Steps:** 7  **Tokens:** 20389 in / 1877 out  **Cost:** $0.0000  **Elapsed:** 37.8s  **Sessions:** 1
