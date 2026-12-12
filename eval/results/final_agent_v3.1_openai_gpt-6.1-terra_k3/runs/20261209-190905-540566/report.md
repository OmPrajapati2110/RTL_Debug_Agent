# Run 20261209-190905-540566

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Corrected the feedback tap from q[2] to q[3] in rtl/lfsr8.v. Simulation PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 20660 in / 586 out  **Cost:** $0.0236  **Elapsed:** 20.5s  **Sessions:** 1
