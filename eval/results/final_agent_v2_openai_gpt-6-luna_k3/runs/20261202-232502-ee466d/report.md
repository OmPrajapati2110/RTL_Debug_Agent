# Run 20261202-232502-ee466d

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2] instead of the specified q[3] tap. Updated rtl/lfsr8.v to use q[7] ^ q[5] ^ q[4] ^ q[3]. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10181 in / 488 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
