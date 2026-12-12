# Run 20261209-175710-9c2d4a

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Root cause: `a` was unsigned, so `a >>> s` shifted in zeros. Changed the RTL expression to `$signed(a) >>> s`. The testbench now reports TEST PASSED; lint passes and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 6  **Tokens:** 15639 in / 473 out  **Cost:** $0.0018  **Elapsed:** 8.6s  **Sessions:** 1
