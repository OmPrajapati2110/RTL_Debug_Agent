# Run 20261209-175432-8862a3

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux mapped sel=01 to c and sel=10 to b. Swapped those case assignments so selections 00, 01, 10, and 11 return a, b, c, and d respectively. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 14103 in / 506 out  **Cost:** $0.0017  **Elapsed:** 8.5s  **Sessions:** 1
