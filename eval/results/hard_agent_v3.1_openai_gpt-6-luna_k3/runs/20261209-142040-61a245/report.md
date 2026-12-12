# Run 20261209-142040-61a245

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found an update-priority bug: busy <= (busy | set_mask) & ~clr_mask cleared a destination when its write-back and a new issue to that register occurred together. Changed the update to clear first, then set. The scoreboard unit test reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 24507 in / 739 out  **Cost:** $0.0028  **Elapsed:** 12.7s  **Sessions:** 1
