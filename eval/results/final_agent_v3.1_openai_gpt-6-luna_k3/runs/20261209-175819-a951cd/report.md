# Run 20261209-175819-a951cd

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The arbiter searched from the previously granted index, so a persistent requester could win repeatedly. Changed the scan to begin one index after the last grant while still checking all four requesters. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 6  **Tokens:** 17985 in / 696 out  **Cost:** $0.0021  **Elapsed:** 9.8s  **Sessions:** 1
