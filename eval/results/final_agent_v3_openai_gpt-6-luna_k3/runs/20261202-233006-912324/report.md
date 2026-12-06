# Run 20261202-233006-912324

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause was the inclusive comparison phase <= duty, which asserted out for duty+1 phases. Changed it to phase < duty. The PWM simulation reports TEST PASSED, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 15732 in / 517 out  **Cost:** $0.0018  **Elapsed:** 8.1s  **Sessions:** 1
