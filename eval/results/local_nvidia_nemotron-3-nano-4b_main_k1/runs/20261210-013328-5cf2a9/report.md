# Run 20261210-013328-5cf2a9

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** fixed

**Summary:** The one-shot timer was staying busy for 6 cycles instead of 5 due to incorrect counter value (cnt <= 3'd6) in rtl/oneshot5.v. Fixed by changing it to cnt <= 3'd5 so that busy is high for exactly 5 clock cycles after start. Simulation PASSED, formal proof PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 431}

**Steps:** 8  **Tokens:** 22331 in / 1691 out  **Cost:** $0.0000  **Elapsed:** 27.9s  **Sessions:** 1
