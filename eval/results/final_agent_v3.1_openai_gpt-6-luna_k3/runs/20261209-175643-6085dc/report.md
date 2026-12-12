# Run 20261209-175643-6085dc

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause was an inclusive phase <= duty comparison, which produced duty+1 high cycles per 16-cycle period. Changed it to phase < duty. The simulation reports TEST PASSED, and formal verification reports PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 15626 in / 497 out  **Cost:** $0.0018  **Elapsed:** 8.8s  **Sessions:** 1
