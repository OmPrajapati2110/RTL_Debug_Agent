# Run 20261209-142102-350df4

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the WRAP16 bug: the word offset sum was only three bits wide, truncating the carry at the end of the 16-word window. Widened it to four bits before applying the wrap mask. The address-generator simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 972}

**Steps:** 6  **Tokens:** 21000 in / 789 out  **Cost:** $0.0025  **Elapsed:** 9.7s  **Sessions:** 1
