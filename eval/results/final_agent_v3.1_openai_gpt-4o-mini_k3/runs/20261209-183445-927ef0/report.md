# Run 20261209-183445-927ef0

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** The PWM output was high for one cycle too long due to the condition used. It has been corrected to ensure it is high for exactly `duty` cycles. The simulation now PASSED, and formal verification was PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 457}

**Steps:** 9  **Tokens:** 20934 in / 673 out  **Cost:** $0.0035  **Elapsed:** 16.8s  **Sessions:** 1
