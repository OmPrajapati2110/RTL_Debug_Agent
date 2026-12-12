# Run 20261209-193642-2c3d52

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Corrected the LFSR feedback tap from q[2] to q[3]. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16884 in / 537 out  **Cost:** $0.0391  **Elapsed:** 9.8s  **Sessions:** 1
