# Run 20261202-232455-d897ba

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback used q[2], but the specified recurrence requires q[3]. Updated the feedback tap in rtl/lfsr8.v. The testbench initially failed and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 5  **Tokens:** 10493 in / 503 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
