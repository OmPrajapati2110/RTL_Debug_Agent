# Run 20261210-051548-f9949d

**Request:** parity_sel returns odd parity when even is selected and vice versa. Please fix it.

**Status:** fixed

**Summary:** The parity_sel module had inverted logic: when odd=1, p was assigned even parity (^data), and when odd=0, p was assigned odd parity (~^data). This caused the total parity (data plus p) to be the opposite of the selected odd/even mode. Fixed by swapping the ternary operands so that p has odd parity when odd=1 and even parity when odd=0, making the total parity equal to the selected odd/even mode. Simulation now passes with 0 errors, and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/parity_sel.v", "bytes": 247}

**Steps:** 13  **Tokens:** 44504 in / 3301 out  **Cost:** $0.0000  **Elapsed:** 65.9s  **Sessions:** 1
