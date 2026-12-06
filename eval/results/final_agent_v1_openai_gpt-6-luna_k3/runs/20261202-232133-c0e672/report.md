# Run 20261202-232133-c0e672

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** The PWM used phase <= duty, which produced duty+1 high cycles per 16-cycle period. Changed it to phase < duty. The supplied simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 5  **Tokens:** 8703 in / 414 out  **Cost:** $0.0011  **Elapsed:** 6.4s  **Sessions:** 1
