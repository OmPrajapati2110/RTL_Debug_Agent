# Run 20261202-232200-3921b3

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The failing simulation showed negative values were shifted with zero-fill because `a` was unsigned. Updated `rtl/ashr8.v` to cast `a` as signed before `>>>`. Re-ran `tb/tb_ashr8.v`; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 5  **Tokens:** 8859 in / 379 out  **Cost:** $0.0011  **Elapsed:** 5.1s  **Sessions:** 1
