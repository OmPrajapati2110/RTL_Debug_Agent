# Run 20261209-175553-21398a

**Request:** The Johnson counter test fails. Please fix the design.

**Status:** fixed

**Summary:** The counter fed back q[3] instead of its inversion, so after reset it remained stuck at 0000. Updated the feedback to ~q[3]. The Johnson counter simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/johnson4.v", "recovered": true}

**Steps:** 6  **Tokens:** 15224 in / 516 out  **Cost:** $0.0018  **Elapsed:** 9.4s  **Sessions:** 2
