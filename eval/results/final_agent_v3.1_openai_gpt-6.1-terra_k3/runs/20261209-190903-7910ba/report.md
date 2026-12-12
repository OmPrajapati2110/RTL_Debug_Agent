# Run 20261209-190903-7910ba

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Corrected the LFSR feedback tap from q[2] to q[3]. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 19564 in / 582 out  **Cost:** $0.0225  **Elapsed:** 25.1s  **Sessions:** 1
