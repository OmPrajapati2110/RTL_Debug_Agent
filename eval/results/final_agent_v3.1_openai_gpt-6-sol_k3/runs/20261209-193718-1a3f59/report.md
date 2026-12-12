# Run 20261209-193718-1a3f59

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Cast the shift operand to signed so arithmetic right shift sign-extends negative inputs. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 7  **Tokens:** 21755 in / 480 out  **Cost:** $0.0483  **Elapsed:** 10.7s  **Sessions:** 1
