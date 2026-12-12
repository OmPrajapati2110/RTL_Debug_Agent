# Run 20261209-175836-fecf69

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** Corrected parity_sel to compute p as odd XOR the reduction parity of data, so the total parity matches the selected mode. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 6  **Tokens:** 16278 in / 458 out  **Cost:** $0.0019  **Elapsed:** 8.3s  **Sessions:** 1
