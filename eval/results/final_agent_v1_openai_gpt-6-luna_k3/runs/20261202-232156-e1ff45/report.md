# Run 20261202-232156-e1ff45

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The unsigned input caused `>>>` to zero-fill negative values. Cast `a` to signed before shifting. The arithmetic-shift testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 5  **Tokens:** 8861 in / 363 out  **Cost:** $0.0011  **Elapsed:** 5.8s  **Sessions:** 1
