# Run 20261209-175711-0558c6

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Root cause: a was unsigned, so the arithmetic right-shift operator zero-filled instead of sign-extending. Updated rtl/ashr8.v to cast a as signed before shifting. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 6  **Tokens:** 18145 in / 480 out  **Cost:** $0.0021  **Elapsed:** 9.0s  **Sessions:** 1
