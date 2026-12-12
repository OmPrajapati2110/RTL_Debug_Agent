# Run 20261209-175634-228af5

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2] instead of the documented q[3] tap. Updated the feedback XOR to q[7] ^ q[5] ^ q[4] ^ q[3]. The self-checking simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16885 in / 569 out  **Cost:** $0.0020  **Elapsed:** 8.9s  **Sessions:** 1
