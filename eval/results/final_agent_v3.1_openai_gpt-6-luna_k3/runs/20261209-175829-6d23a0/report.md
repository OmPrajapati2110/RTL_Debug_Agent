# Run 20261209-175829-6d23a0

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The conditional in parity_sel produced the complement of the required parity bit for both modes. Replaced it with `odd ^ (^data)`. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 232}

**Steps:** 5  **Tokens:** 11926 in / 413 out  **Cost:** $0.0014  **Elapsed:** 7.7s  **Sessions:** 1
