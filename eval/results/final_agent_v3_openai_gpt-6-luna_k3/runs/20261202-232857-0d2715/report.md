# Run 20261202-232857-0d2715

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The module currently computes reduction XOR of the 8-bit input, which is the odd-parity bit (it makes the total number of 1s even when appended). There is no testbench or specification to establish whether this is intended versus the opposite polarity. The user could not clarify, so I made no changes.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 6516 in / 182 out  **Cost:** $0.0007  **Elapsed:** 5.6s  **Sessions:** 1
