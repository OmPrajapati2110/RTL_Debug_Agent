# Run 20261209-183546-4b8183

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Changed input/output to signed to preserve the sign bit during arithmetic shifts. The simulation passed and formal verification proved the design.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 214}

**Steps:** 8  **Tokens:** 24261 in / 332 out  **Cost:** $0.0038  **Elapsed:** 11.4s  **Sessions:** 1
