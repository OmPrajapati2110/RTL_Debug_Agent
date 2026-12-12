# Run 20261209-175554-b27ac1

**Request:** The Johnson counter test fails. Please fix the design.

**Status:** fixed

**Summary:** The Johnson counter fed back q[3] without inversion, so it stayed at zero after reset. Updated rtl/johnson4.v to feed back ~q[3]. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/johnson4.v", "recovered": true}

**Steps:** 6  **Tokens:** 15219 in / 511 out  **Cost:** $0.0018  **Elapsed:** 8.7s  **Sessions:** 2
