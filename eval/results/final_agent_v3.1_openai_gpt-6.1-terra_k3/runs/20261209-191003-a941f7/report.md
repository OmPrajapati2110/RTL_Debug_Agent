# Run 20261209-191003-a941f7

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Cast the shift operand to signed so arithmetic right shifts sign-extend negative inputs. Simulation passed, formal properties were proven, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 6  **Tokens:** 19989 in / 465 out  **Cost:** $0.0223  **Elapsed:** 15.9s  **Sessions:** 1
