# Run 20261209-140337-ec2acd

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Root cause: the scoreboard applied write-back clear after issue set, so a same-cycle write-back to the same destination erased the newly issued write's busy bit. Changed update priority to clear first, then set. The unit simulation passes, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 24818 in / 759 out  **Cost:** $0.0029  **Elapsed:** 13.1s  **Sessions:** 1
