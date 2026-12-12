# Run 20261209-175648-3d886b

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause was an inclusive phase <= duty comparison, which produced duty+1 high cycles per 16-cycle period. Changed it to phase < duty. The PWM testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 15845 in / 509 out  **Cost:** $0.0018  **Elapsed:** 8.4s  **Sessions:** 1
