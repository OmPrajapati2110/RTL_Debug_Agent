# Run 20261202-232824-64858c

**Request:** The ALU testbench reports errors. Please fix the ALU.

**Status:** fixed

**Summary:** The subtraction opcode incorrectly calculated b-a instead of the documented a-b. Updated the operand order in rtl/alu8.v. The ALU testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/alu8.v", "bytes": 571}

**Steps:** 6  **Tokens:** 15292 in / 543 out  **Cost:** $0.0018  **Elapsed:** 8.2s  **Sessions:** 1
