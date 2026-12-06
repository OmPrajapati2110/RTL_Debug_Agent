# Run 20261202-232832-ff4585

**Request:** The ALU testbench reports errors. Please fix the ALU.

**Status:** fixed

**Summary:** The subtraction opcode used b-a instead of the documented and tested a-b. Changed the operand order in rtl/alu8.v; the ALU testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/alu8.v", "bytes": 571}

**Steps:** 6  **Tokens:** 16010 in / 539 out  **Cost:** $0.0019  **Elapsed:** 8.0s  **Sessions:** 1
