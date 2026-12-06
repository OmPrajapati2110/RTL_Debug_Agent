# Run 20261202-232257-55ffe9

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The original logic inverted the selected parity: odd=0 produced odd total parity, and odd=1 produced even total parity. Updated the parity bit to `odd ^ (^data)`. The self-checking simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 10019 in / 394 out  **Cost:** $0.0012  **Elapsed:** 6.1s  **Sessions:** 1
