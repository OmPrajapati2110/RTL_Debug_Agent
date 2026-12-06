# Run 20261202-233002-4d880b

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Root cause was an incorrect feedback tap: the RTL used q[2] instead of the specified q[3]. Updated the XOR tap. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16949 in / 580 out  **Cost:** $0.0020  **Elapsed:** 8.7s  **Sessions:** 1
