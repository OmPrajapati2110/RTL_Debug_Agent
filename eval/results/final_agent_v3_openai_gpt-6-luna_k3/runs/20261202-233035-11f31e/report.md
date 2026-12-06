# Run 20261202-233035-11f31e

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Root cause: `a` was unsigned, so `a >>> s` performed a logical shift and inserted zeros for negative values. Added a signed 8-bit intermediate and shifted that instead. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 265}

**Steps:** 6  **Tokens:** 15794 in / 500 out  **Cost:** $0.0018  **Elapsed:** 8.5s  **Sessions:** 1
