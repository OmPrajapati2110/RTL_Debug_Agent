# Run 20261202-232133-13ea96

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2], while the documented polynomial and testbench recurrence require q[3]. Updated the feedback tap to q[3]. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10499 in / 503 out  **Cost:** $0.0013  **Elapsed:** 7.1s  **Sessions:** 1
