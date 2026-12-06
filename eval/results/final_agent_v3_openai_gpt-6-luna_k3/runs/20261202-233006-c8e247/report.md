# Run 20261202-233006-c8e247

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The feedback tap incorrectly used q[2]; the specified polynomial and recurrence require q[3]. Updated the tap. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 17256 in / 563 out  **Cost:** $0.0020  **Elapsed:** 9.6s  **Sessions:** 1
