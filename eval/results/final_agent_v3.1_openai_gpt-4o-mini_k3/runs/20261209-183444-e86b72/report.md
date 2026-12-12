# Run 20261209-183444-e86b72

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The 8-bit LFSR was corrected by updating the feedback polynomial to use q[3] instead of q[2].

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 472}

**Steps:** 8  **Tokens:** 20776 in / 670 out  **Cost:** $0.0035  **Elapsed:** 14.9s  **Sessions:** 1
