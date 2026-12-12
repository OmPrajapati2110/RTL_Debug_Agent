# Run 20261209-190925-310014

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Changed the PWM comparison from phase <= duty to phase < duty, removing the extra high cycle. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 19224 in / 521 out  **Cost:** $0.0218  **Elapsed:** 15.7s  **Sessions:** 1
