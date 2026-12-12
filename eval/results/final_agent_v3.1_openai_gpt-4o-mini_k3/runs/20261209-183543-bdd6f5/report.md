# Run 20261209-183543-bdd6f5

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Fixed the arithmetic right shift to handle signed values correctly by declaring inputs and outputs as signed. Verified with formal properties and passed all assertions.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 214}

**Steps:** 9  **Tokens:** 29080 in / 398 out  **Cost:** $0.0046  **Elapsed:** 14.8s  **Sessions:** 1
