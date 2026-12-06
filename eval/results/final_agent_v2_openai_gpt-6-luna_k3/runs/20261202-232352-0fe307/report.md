# Run 20261202-232352-0fe307

**Request:** The ALU testbench reports errors. Please fix the ALU.

**Status:** fixed

**Summary:** The subtraction opcode was implemented as b-a despite the documented/tested behavior a-b. Updated the RTL operand order. The ALU testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/alu8.v", "bytes": 571}

**Steps:** 5  **Tokens:** 8913 in / 521 out  **Cost:** $0.0012  **Elapsed:** 6.5s  **Sessions:** 1
