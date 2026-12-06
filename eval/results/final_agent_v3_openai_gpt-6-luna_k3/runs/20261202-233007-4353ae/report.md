# Run 20261202-233007-4353ae

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** Root cause was the inclusive phase <= duty comparison, which made the output high for duty+1 cycles. Changed it to phase < duty. The PWM simulation reports TEST PASSED, and formal verification reports PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 6  **Tokens:** 16337 in / 500 out  **Cost:** $0.0019  **Elapsed:** 8.2s  **Sessions:** 1
