# Run 20261202-233150-31f027

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity selector condition was reversed. Updated rtl/parity_sel.v to compute p = odd XOR reduction-XOR(data), giving the requested total parity. The self-checking simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 6  **Tokens:** 16253 in / 455 out  **Cost:** $0.0019  **Elapsed:** 8.1s  **Sessions:** 1
