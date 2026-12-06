# Run 20261108-145736-0b8be4

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux4 module had swapped the assignments for inputs b and c in the case statement, causing incorrect outputs when sel was 1 or 2. Fixed by correcting y = b for 2'b01 and y = c for 2'b10 to match index-based selection. Simulation passed.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 298}

**Steps:** 7  **Tokens:** 14201 in / 1740 out  **Cost:** $0.0000  **Elapsed:** 37.4s  **Sessions:** 1
