# Run 20261209-183659-063a69

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Implemented correct RAW hazard handling by preventing simultaneous clear and set of the same register bit. The scoreboard now preserves busy status when a write-back occurs in the same cycle as an issue, eliminating rare RAW hazards.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1317}

**Steps:** 8  **Tokens:** 14837 in / 947 out  **Cost:** $0.0000  **Elapsed:** 15.5s  **Sessions:** 1
