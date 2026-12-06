# Run 20261202-232732-0ae0de

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity selection expression was reversed: it produced p for the opposite total parity. Updated the logic to p = odd XOR (^data), matching the documented meaning and assertion. The testbench initially failed and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 9981 in / 379 out  **Cost:** $0.0012  **Elapsed:** 6.0s  **Sessions:** 1
