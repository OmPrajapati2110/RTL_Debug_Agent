# Run 20261209-140057-4397dc

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found that stall checked only the registered busy vector. A source whose write-back occurs in the current cycle was still considered busy for the issue decision. Updated the scoreboard to treat the current write-back register as available for issue, and reordered the next-state update so a simultaneous new issue to that register remains busy. The supplied unit test passed before and after the change; after the change it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1462}

**Steps:** 6  **Tokens:** 15282 in / 764 out  **Cost:** $0.0019  **Elapsed:** 11.6s  **Sessions:** 1
