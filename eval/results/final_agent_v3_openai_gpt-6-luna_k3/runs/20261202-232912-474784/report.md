# Run 20261202-232912-474784

**Request:** decoder3to8 lights the wrong output line. Please fix it.

**Status:** denied

**Summary:** Simulation confirms the decoder asserts the output one position above the requested line because the RTL shifts by a+1. I proposed changing the shift amount to a, but the reviewer denied the patch and no files were changed. The simulation remains failing.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 10377 in / 369 out  **Cost:** $0.0012  **Elapsed:** 6.4s  **Sessions:** 1
