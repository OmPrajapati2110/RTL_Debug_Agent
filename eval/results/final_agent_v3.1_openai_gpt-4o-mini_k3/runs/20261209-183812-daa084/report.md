# Run 20261209-183812-daa084

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity selection logic was inverted, causing odd parity when even was selected and vice versa. The design was corrected, and the test passed successfully.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 238}

**Steps:** 9  **Tokens:** 22810 in / 306 out  **Cost:** $0.0036  **Elapsed:** 11.7s  **Sessions:** 1
