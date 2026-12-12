# Run 20261209-182606-319bb6

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed RAW hazard by preventing write‑back from clearing a register that is simultaneously re‑issued in the same cycle.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1494}

**Steps:** 12  **Tokens:** 22484 in / 1201 out  **Cost:** $0.0000  **Elapsed:** 19.6s  **Sessions:** 1
