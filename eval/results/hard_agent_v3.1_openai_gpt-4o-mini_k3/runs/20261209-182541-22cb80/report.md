# Run 20261209-182541-22cb80

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** needs_info

**Summary:** The scoreboard has a RAW hazard issue where the busy status may not be accurately reflected during simultaneous write-backs and issues. Formal verification failed due to this problem, and no additional information was provided.

**Approved writes:**
- none

**Steps:** 6  **Tokens:** 14353 in / 239 out  **Cost:** $0.0023  **Elapsed:** 7.9s  **Sessions:** 1
