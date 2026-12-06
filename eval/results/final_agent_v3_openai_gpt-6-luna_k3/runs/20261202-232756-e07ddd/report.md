# Run 20261202-232756-e07ddd

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The select branches for 01 and 10 were reversed. Swapped their input assignments in rtl/mux4.v. The provided simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 5  **Tokens:** 10633 in / 425 out  **Cost:** $0.0013  **Elapsed:** 8.1s  **Sessions:** 1
