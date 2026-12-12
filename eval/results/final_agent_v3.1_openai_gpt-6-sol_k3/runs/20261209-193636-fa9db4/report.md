# Run 20261209-193636-fa9db4

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Corrected the LFSR feedback tap from q[2] to q[3]. Simulation reports TEST PASSED; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16894 in / 542 out  **Cost:** $0.0392  **Elapsed:** 10.2s  **Sessions:** 1
