# Run 20261209-193652-d954dd

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Changed PWM output comparison from phase <= duty to phase < duty, removing the extra high cycle. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 15345 in / 479 out  **Cost:** $0.0355  **Elapsed:** 9.1s  **Sessions:** 1
