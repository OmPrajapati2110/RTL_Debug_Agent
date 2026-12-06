# Run 20261108-145714-710aa6

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** Mux4 was returning wrong input for select values 2'b01 and 2'b10. The mapping in the case statement had a and c swapped for sel=01, and b and d swapped for sel=10. Fixed by correcting assignments: sel=00 -> a; sel=01 -> b; sel=10 -> c; else -> d.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 288}

**Steps:** 6  **Tokens:** 11674 in / 960 out  **Cost:** $0.0000  **Elapsed:** 21.8s  **Sessions:** 1
