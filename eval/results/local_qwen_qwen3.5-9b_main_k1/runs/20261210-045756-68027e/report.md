# Run 20261210-045756-68027e

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The original design used logical right shift (>>>), which treats inputs as unsigned and shifts in zeros. This broke arithmetic right shift for negative signed inputs. Fixed by using two's complement negation approach: for negative inputs (a[7]==1), compute ~a, do logical right shift, then negate back. Simulation now PASSES and formal verification shows PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 443}
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 217}
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 238}
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 235}

**Steps:** 18  **Tokens:** 91377 in / 17429 out  **Cost:** $0.0000  **Elapsed:** 332.3s  **Sessions:** 1
