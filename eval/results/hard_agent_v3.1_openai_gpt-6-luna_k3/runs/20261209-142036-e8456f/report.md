# Run 20261209-142036-e8456f

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Root cause: simultaneous write-back and issue to the same register let the clear override the new pending write, falsely marking it available and allowing a RAW hazard. Changed the busy update so issue-set has priority over write-back clear. The scoreboard test reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 25021 in / 786 out  **Cost:** $0.0029  **Elapsed:** 13.2s  **Sessions:** 1
