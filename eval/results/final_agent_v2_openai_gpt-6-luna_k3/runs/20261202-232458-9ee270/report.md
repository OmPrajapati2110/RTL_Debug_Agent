# Run 20261202-232458-9ee270

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback tapped q[2] instead of the specified q[3]. Updated the RTL feedback XOR to q[7] ^ q[5] ^ q[4] ^ q[3]. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10499 in / 518 out  **Cost:** $0.0013  **Elapsed:** 6.2s  **Sessions:** 1
