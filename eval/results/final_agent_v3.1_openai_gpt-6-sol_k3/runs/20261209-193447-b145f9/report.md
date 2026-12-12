# Run 20261209-193447-b145f9

**Request:** The serial-in shift register shifts the wrong way. Please fix it.

**Status:** fixed

**Summary:** Corrected the shift direction so serial input enters at the LSB and existing bits move toward the MSB. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/shift_reg.v", "bytes": 377}

**Steps:** 5  **Tokens:** 14331 in / 490 out  **Cost:** $0.0336  **Elapsed:** 10.0s  **Sessions:** 1
