# Run 20261210-005954-5af32b

**Request:** The mod-12 counter counts to 12 instead of wrapping after 11. Please fix it.

**Status:** fixed

**Summary:** Fixed mod-12 counter design: it was writing value 12 then resetting, but should wrap at 11. Changed condition from q==4'd12 to q==4'd11 in always block. Simulation now passes (no errors). Formal verification proves all properties hold.

**Approved writes:**
- {"ok": true, "path": "rtl/mod12.v", "bytes": 302}

**Steps:** 9  **Tokens:** 24976 in / 2485 out  **Cost:** $0.0000  **Elapsed:** 39.7s  **Sessions:** 1
