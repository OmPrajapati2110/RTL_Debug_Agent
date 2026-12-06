# Run 20261202-233034-bbb61d

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The shift operand was unsigned, so >>> zero-filled negative values. Added a signed 8-bit intermediate before shifting. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 265}

**Steps:** 6  **Tokens:** 15621 in / 465 out  **Cost:** $0.0018  **Elapsed:** 8.5s  **Sessions:** 1
