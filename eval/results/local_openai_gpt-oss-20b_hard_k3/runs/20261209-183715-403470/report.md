# Run 20261209-183715-403470

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Removed premature clear of destination register when issued in same cycle, eliminating RAW hazards. All simulation and formal checks pass.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1501}

**Steps:** 11  **Tokens:** 23753 in / 1073 out  **Cost:** $0.0000  **Elapsed:** 18.5s  **Sessions:** 1
