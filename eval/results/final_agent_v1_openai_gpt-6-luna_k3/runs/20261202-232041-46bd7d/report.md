# Run 20261202-232041-46bd7d

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The workspace contains only rtl/parity_gen.v and no testbench or specification. The implementation assigns p = ^data, which is the reduction XOR (oddness of the input population count), but it is unclear whether p is intended as an even-parity bit or an odd-parity bit. The user could not clarify, so no design change was made.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 4703 in / 226 out  **Cost:** $0.0006  **Elapsed:** 5.7s  **Sessions:** 1
