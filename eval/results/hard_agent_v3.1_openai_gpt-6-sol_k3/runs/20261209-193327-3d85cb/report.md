# Run 20261209-193327-3d85cb

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed scoreboard update priority: a same-cycle write-back was clearing a newly issued write to the same register, permitting a RAW hazard. The unit test and new regression test pass; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 27355 in / 1467 out  **Cost:** $0.0694  **Elapsed:** 16.2s  **Sessions:** 1
