# Run 20261209-193723-22a9e7

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Cast the unsigned input to signed before arithmetic right shift, preserving the sign bit. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 6  **Tokens:** 19099 in / 473 out  **Cost:** $0.0429  **Elapsed:** 9.4s  **Sessions:** 1
