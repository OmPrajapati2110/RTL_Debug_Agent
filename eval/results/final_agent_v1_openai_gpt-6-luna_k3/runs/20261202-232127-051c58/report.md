# Run 20261202-232127-051c58

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2] instead of the specified q[3]. Updated the feedback tap to q[3]; the testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10175 in / 469 out  **Cost:** $0.0013  **Elapsed:** 6.5s  **Sessions:** 1
