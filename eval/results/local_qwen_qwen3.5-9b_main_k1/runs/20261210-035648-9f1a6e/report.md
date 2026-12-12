# Run 20261210-035648-9f1a6e

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux4 case statement had b and c swapped: sel=1 assigned c (wrong) and sel=2 assigned b (wrong). Fixed by swapping the assignments so sel=1→b and sel=2→c. Simulation now passes and formal proof shows PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 280}

**Steps:** 8  **Tokens:** 23267 in / 1703 out  **Cost:** $0.0000  **Elapsed:** 34.8s  **Sessions:** 1
