# Run 20261202-233157-737212

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** Corrected parity_sel so p = odd XOR reduction-XOR(data), making the total parity match the selected even/odd mode. The testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 6  **Tokens:** 16340 in / 450 out  **Cost:** $0.0019  **Elapsed:** 7.6s  **Sessions:** 1
