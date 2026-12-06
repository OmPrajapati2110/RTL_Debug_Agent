# Run 20261202-232156-40d5f9

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The input was unsigned, so >>> zero-filled vacated bits. Cast a to signed before shifting. The arithmetic shift testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 5  **Tokens:** 8853 in / 355 out  **Cost:** $0.0011  **Elapsed:** 6.2s  **Sessions:** 1
