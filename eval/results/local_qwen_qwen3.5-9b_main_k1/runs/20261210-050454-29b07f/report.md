# Run 20261210-050454-29b07f

**Request:** The mod-12 counter counts to 12 instead of wrapping after 11. Please fix it.

**Status:** fixed

**Summary:** The mod-12 counter had the wrong wrap condition: it wrapped at q==12 instead of q==11, causing it to count 0..12 (13 values) instead of 0..11 (12 values). Changed the condition from `q == 4'd12` to `q == 4'd11`. Simulation now PASSES and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mod12.v", "bytes": 302}

**Steps:** 9  **Tokens:** 26978 in / 1741 out  **Cost:** $0.0000  **Elapsed:** 35.9s  **Sessions:** 1
