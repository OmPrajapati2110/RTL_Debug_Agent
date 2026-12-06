# Run 20261202-232524-5e675a

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The failing simulation showed negative inputs were zero-filled because `a` was unsigned. Updated rtl/ashr8.v to cast the operand to signed before `>>>`. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 5  **Tokens:** 8847 in / 361 out  **Cost:** $0.0011  **Elapsed:** 5.9s  **Sessions:** 1
