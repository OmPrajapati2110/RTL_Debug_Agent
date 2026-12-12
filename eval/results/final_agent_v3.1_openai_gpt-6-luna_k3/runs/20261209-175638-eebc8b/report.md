# Run 20261209-175638-eebc8b

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2] instead of the specified q[3] tap. Updated the feedback equation to q[7] ^ q[5] ^ q[4] ^ q[3]. The testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 17345 in / 619 out  **Cost:** $0.0020  **Elapsed:** 9.3s  **Sessions:** 1
