# Run 20261209-142037-b32f93

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found the RAW hazard: busy was updated with clear-after-set, so if a write-back and a new issue targeted the same register in one cycle, the clear won and erased the new pending write. Changed the update order so write-back clears first and issue sets afterward. The supplied simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 24608 in / 758 out  **Cost:** $0.0028  **Elapsed:** 12.2s  **Sessions:** 1
