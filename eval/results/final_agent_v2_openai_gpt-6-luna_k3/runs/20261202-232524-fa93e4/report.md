# Run 20261202-232524-fa93e4

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The test initially failed for negative operands because `a` was unsigned, making `a >>> s` zero-fill. Added a signed 8-bit intermediate and shifted it arithmetically. The simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 265}

**Steps:** 5  **Tokens:** 9431 in / 421 out  **Cost:** $0.0012  **Elapsed:** 6.2s  **Sessions:** 1
