# Run 20261209-175718-458ee0

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** The register's in_ready was tied directly to out_ready, so an empty stage could not accept input unless the downstream was ready. Changed it to `~out_valid | out_ready`, allowing acceptance while empty and replacement on a simultaneous consume. The provided simulation now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 726}

**Steps:** 6  **Tokens:** 16636 in / 617 out  **Cost:** $0.0020  **Elapsed:** 9.5s  **Sessions:** 1
