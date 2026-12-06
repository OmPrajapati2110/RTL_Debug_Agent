# Run 20261202-233011-47b611

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause: the PWM used an inclusive phase <= duty comparison, producing duty+1 high cycles per 16-cycle period. Changed it to phase < duty. The testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 16047 in / 548 out  **Cost:** $0.0019  **Elapsed:** 10.0s  **Sessions:** 1
