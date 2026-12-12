# Run 20261209-175432-ef9eca

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The sel=01 and sel=10 case arms were reversed. Swapped the b and c assignments. The testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 14945 in / 514 out  **Cost:** $0.0018  **Elapsed:** 8.9s  **Sessions:** 1
