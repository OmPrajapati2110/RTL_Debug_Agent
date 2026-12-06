# Run 20261202-232815-bf8657

**Request:** The serial-in shift register shifts the wrong way. Please fix it.

**Status:** fixed

**Summary:** The register shifted right and inserted din at the MSB, contradicting the specified LSB-in/MSB movement. Changed the enabled update to q <= {q[6:0], din}. The shift-register testbench passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/shift_reg.v", "bytes": 377}

**Steps:** 6  **Tokens:** 15439 in / 485 out  **Cost:** $0.0018  **Elapsed:** 8.1s  **Sessions:** 1
