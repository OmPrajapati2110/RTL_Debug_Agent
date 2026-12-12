# Run 20261209-175718-2b2f36

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause: in_ready was tied directly to out_ready, so an empty register could not accept data while the downstream was stalled. Changed it to !out_valid || out_ready, and only overwrite out_data when accepting valid input. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 770}

**Steps:** 6  **Tokens:** 16625 in / 618 out  **Cost:** $0.0020  **Elapsed:** 9.3s  **Sessions:** 1
