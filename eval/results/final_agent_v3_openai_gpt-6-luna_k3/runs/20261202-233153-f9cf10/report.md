# Run 20261202-233153-f9cf10

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** Root cause was reversed parity selection in rtl/parity_sel.v. Updated p to odd XOR reduction-XOR(data), so the total parity matches odd=0/even and odd=1/odd. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 6  **Tokens:** 16361 in / 466 out  **Cost:** $0.0019  **Elapsed:** 8.0s  **Sessions:** 1
