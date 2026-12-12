# Run 20261209-183749-03cce8

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** The Gray-code counter was fixed to change only one bit at a time by correcting the Gray code calculation to g = b ^ (b >> 1). The simulation passed after the fix, and formal verification proved the design correct against all properties.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 415}

**Steps:** 9  **Tokens:** 23581 in / 1135 out  **Cost:** $0.0042  **Elapsed:** 19.9s  **Sessions:** 1
