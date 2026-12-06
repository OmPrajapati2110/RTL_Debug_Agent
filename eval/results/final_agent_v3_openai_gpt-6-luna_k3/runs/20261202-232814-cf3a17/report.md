# Run 20261202-232814-cf3a17

**Request:** The serial-in shift register shifts the wrong way. Please fix it.

**Status:** fixed

**Summary:** The register shifted in the opposite direction from its documented behavior, inserting din at the MSB. Changed the shift expression to {q[6:0], din}; the testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/shift_reg.v", "bytes": 377}

**Steps:** 6  **Tokens:** 15442 in / 482 out  **Cost:** $0.0018  **Elapsed:** 8.5s  **Sessions:** 1
