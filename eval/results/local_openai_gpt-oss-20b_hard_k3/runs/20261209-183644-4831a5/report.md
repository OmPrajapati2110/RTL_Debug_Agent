# Run 20261209-183644-4831a5

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Corrected scoreboard write‑back logic to keep a register busy when an issue and write‑back occur in the same cycle, preventing RAW hazards.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1336}

**Steps:** 9  **Tokens:** 16173 in / 932 out  **Cost:** $0.0000  **Elapsed:** 15.4s  **Sessions:** 1
