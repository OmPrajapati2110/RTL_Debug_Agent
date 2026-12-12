# Run 20261209-175528-e55e9e

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The workspace contains only rtl/parity_gen.v, which currently assigns p = ^data. No testbench or specification establishes whether p should be even parity, odd parity, or the XOR reduction itself. The user is unsure of the intended behavior, so I cannot make a correct design change without guessing.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 6524 in / 186 out  **Cost:** $0.0007  **Elapsed:** 6.4s  **Sessions:** 1
