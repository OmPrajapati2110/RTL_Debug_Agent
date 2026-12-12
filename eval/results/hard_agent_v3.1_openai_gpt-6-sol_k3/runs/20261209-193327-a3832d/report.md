# Run 20261209-193327-a3832d

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed simultaneous write-back and issue to the same register: write-back previously cleared the newly issued write's busy bit, allowing a RAW hazard. The scoreboard unit test passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 6  **Tokens:** 20883 in / 708 out  **Cost:** $0.0488  **Elapsed:** 11.9s  **Sessions:** 1
