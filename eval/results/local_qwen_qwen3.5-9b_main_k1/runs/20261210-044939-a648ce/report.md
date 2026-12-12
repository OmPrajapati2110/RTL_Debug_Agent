# Run 20261210-044939-a648ce

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** The PWM output was high one cycle too long because the output logic used `phase <= duty` which makes phase=duty also high. Changed to `phase < duty` so exactly duty cycles are high per 16-cycle period. Simulation now passes and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 456}

**Steps:** 9  **Tokens:** 24515 in / 2396 out  **Cost:** $0.0000  **Elapsed:** 47.5s  **Sessions:** 1
