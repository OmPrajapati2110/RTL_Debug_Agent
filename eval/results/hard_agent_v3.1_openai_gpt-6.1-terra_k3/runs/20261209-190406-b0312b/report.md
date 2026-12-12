# Run 20261209-190406-b0312b

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed write-back incorrectly clearing a simultaneous new issue to the same destination by giving the issue set priority. The existing unit test passes; a new collision regression fails on the original and passes on the fix. Formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 5  **Tokens:** 17628 in / 1119 out  **Cost:** $0.0232  **Elapsed:** 22.9s  **Sessions:** 1
