# Run 20261209-175642-7cdf8f

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause: the inclusive comparison phase <= duty produced duty+1 high cycles per 16-cycle period. Changed it to phase < duty. The PWM testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 16500 in / 534 out  **Cost:** $0.0019  **Elapsed:** 8.7s  **Sessions:** 1
