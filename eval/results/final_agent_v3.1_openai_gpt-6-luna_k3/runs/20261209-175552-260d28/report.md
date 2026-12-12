# Run 20261209-175552-260d28

**Request:** decoder3to8 lights the wrong output line. Please fix it.

**Status:** denied

**Summary:** The simulation demonstrated an off-by-one decode: enabled inputs selected the next output bit (with input 7 wrapping to bit 0). I proposed changing the shift amount from a+1 to a, matching the testbench and formal properties. The reviewer denied the patch, so no design change was written and the test remains failing.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 10368 in / 381 out  **Cost:** $0.0012  **Elapsed:** 6.9s  **Sessions:** 1
