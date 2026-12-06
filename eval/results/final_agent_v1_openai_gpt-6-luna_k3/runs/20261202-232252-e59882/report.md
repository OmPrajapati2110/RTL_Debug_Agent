# Run 20261202-232252-e59882

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The original expression inverted the requested parity selection. Updated parity generation to `p = odd ^ (^data)`, which makes the combined data and parity bit even for odd=0 and odd for odd=1. The parity_sel testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 9705 in / 375 out  **Cost:** $0.0012  **Elapsed:** 5.7s  **Sessions:** 1
