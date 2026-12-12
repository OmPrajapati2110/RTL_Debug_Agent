# Run 20261209-190905-8fad51

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Changed the PWM comparison from phase <= duty to phase < duty, removing the extra high cycle. Simulation passed and formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 19038 in / 520 out  **Cost:** $0.0216  **Elapsed:** 25.6s  **Sessions:** 1
