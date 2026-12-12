# Run 20261209-191013-91d1a3

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Cast the shift operand to signed so negative inputs are sign-extended. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 6  **Tokens:** 19004 in / 454 out  **Cost:** $0.0213  **Elapsed:** 14.6s  **Sessions:** 1
