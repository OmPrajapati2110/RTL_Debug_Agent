# Run 20261209-183548-40ad80

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Changed input and output of ashr8 module to signed types to properly handle negative values during arithmetic right shift. Simulation passed and formal verification proven.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 296}

**Steps:** 8  **Tokens:** 24999 in / 583 out  **Cost:** $0.0041  **Elapsed:** 14.3s  **Sessions:** 1
