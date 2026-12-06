# Run 20261202-232726-9ea02e

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The original expression inverted the required parity selection. Updated rtl/parity_sel.v to assign p = ^data ^ odd, so the total parity matches the selected mode. Simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 230}

**Steps:** 5  **Tokens:** 9991 in / 378 out  **Cost:** $0.0012  **Elapsed:** 5.7s  **Sessions:** 1
