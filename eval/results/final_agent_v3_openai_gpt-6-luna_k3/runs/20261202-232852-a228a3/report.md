# Run 20261202-232852-a228a3

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The only design is rtl/parity_gen.v, which currently assigns p = ^data (the reduction XOR). There are no testbenches or specification files to define whether p should indicate odd parity or be a bit that makes the byte's total parity even/odd. The user could not clarify the intended behavior, so I made no changes.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 6834 in / 228 out  **Cost:** $0.0008  **Elapsed:** 5.6s  **Sessions:** 1
