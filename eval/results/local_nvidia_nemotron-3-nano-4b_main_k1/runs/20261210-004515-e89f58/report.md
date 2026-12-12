# Run 20261210-004515-e89f58

**Request:** The PWM output is high one cycle too long per period. Please fix the design.

**Status:** fixed

**Summary:** PWM output was high one cycle too long due to using `<=` instead of `<` in assignment condition. Fixed by changing `assign out = (phase <= duty);` to `assign out = (phase < duty);`. Verified via simulation and formal proof; all tests PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/pwm4.v", "bytes": 508}

**Steps:** 12  **Tokens:** 45971 in / 3527 out  **Cost:** $0.0000  **Elapsed:** 57.7s  **Sessions:** 1
