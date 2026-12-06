# Run 20261202-232255-98ad8b

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** Root cause: parity_sel's conditional inverted the selected parity in even mode and produced the wrong total parity in both modes. Replaced it with p = odd XOR reduction-XOR(data), so the total parity matches odd. The supplied testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 10003 in / 395 out  **Cost:** $0.0012  **Elapsed:** 5.8s  **Sessions:** 1
