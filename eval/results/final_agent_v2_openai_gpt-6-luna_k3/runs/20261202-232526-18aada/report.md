# Run 20261202-232526-18aada

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The arithmetic shift used an unsigned operand, causing zero-fill for negative values. Cast `a` to signed before shifting. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 5  **Tokens:** 9371 in / 376 out  **Cost:** $0.0011  **Elapsed:** 6.5s  **Sessions:** 1
