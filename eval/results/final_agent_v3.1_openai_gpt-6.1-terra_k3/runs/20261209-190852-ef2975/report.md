# Run 20261209-190852-ef2975

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Corrected the feedback tap from q[2] to q[3] in rtl/lfsr8.v. Simulation PASSED and formal properties were PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 19101 in / 566 out  **Cost:** $0.0219  **Elapsed:** 17.8s  **Sessions:** 1
