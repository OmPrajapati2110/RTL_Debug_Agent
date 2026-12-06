# Run 20261202-233039-291a80

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Root cause: `a` was unsigned, so `a >>> s` zero-filled rather than sign-extending. Added a signed 8-bit intermediate before shifting. The testbench now reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 265}

**Steps:** 6  **Tokens:** 16417 in / 512 out  **Cost:** $0.0019  **Elapsed:** 8.6s  **Sessions:** 1
