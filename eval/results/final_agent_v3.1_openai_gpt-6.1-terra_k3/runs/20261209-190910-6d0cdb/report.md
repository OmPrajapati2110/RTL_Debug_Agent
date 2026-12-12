# Run 20261209-190910-6d0cdb

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Changed the PWM comparison from phase <= duty to phase < duty, eliminating the extra high cycle. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 19696 in / 519 out  **Cost:** $0.0223  **Elapsed:** 20.9s  **Sessions:** 1
