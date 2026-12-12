# Run 20261209-175837-47a51c

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity output logic selected the inverse of the requested total parity. Updated p to reduction-XOR(data) XOR odd. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 11922 in / 406 out  **Cost:** $0.0014  **Elapsed:** 7.4s  **Sessions:** 1
