# Run 20261202-232502-4ab81c

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** The PWM used an inclusive comparison (phase <= duty), producing one extra high cycle per 16-cycle period. Changed it to phase < duty. The self-checking simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 11044 in / 446 out  **Cost:** $0.0013  **Elapsed:** 7.1s  **Sessions:** 1
