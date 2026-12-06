# Run 20261202-232131-3fac57

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2] instead of the specified q[3] tap. Updated the feedback XOR taps in rtl/lfsr8.v. The testbench now reports TEST PASSED, and RTL lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10572 in / 540 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
