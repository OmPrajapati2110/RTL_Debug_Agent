# Run 20261209-182557-a2bb41

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed RAW hazard in scoreboard by ensuring registers stay busy if written back in the same cycle as issuing.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1498}

**Steps:** 8  **Tokens:** 24804 in / 1349 out  **Cost:** $0.0045  **Elapsed:** 24.2s  **Sessions:** 1
