# Run 20261202-232727-808c7a

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity select expression was inverted: even mode generated odd total parity and vice versa. Updated p to odd XOR the reduction XOR of data. The self-checking simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 6  **Tokens:** 11676 in / 387 out  **Cost:** $0.0014  **Elapsed:** 7.1s  **Sessions:** 1
