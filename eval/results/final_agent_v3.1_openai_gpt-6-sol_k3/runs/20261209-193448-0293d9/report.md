# Run 20261209-193448-0293d9

**Request:** The serial-in shift register shifts the wrong way. Please fix it.

**Status:** fixed

**Summary:** Corrected the enabled shift so din enters at bit 0 and existing bits move toward bit 7. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/shift_reg.v", "bytes": 377}

**Steps:** 6  **Tokens:** 15328 in / 459 out  **Cost:** $0.0352  **Elapsed:** 9.2s  **Sessions:** 1
