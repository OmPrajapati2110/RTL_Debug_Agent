# Run 20261202-232957-09cc31

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** Root cause was an incorrect LFSR feedback tap: RTL used q[2], while the specified polynomial, testbench, and formal property require q[3]. Updated the feedback XOR tap. Simulation reports TEST PASSED and formal verification reports PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16888 in / 558 out  **Cost:** $0.0020  **Elapsed:** 8.3s  **Sessions:** 1
