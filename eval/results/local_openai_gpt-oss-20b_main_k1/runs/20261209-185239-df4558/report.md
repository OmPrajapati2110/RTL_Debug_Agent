# Run 20261209-185239-df4558

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Pipeline register stalled because in_ready was tied only to out_ready, preventing acceptance when empty. Updated in_ready logic to allow new data when register is empty or downstream ready, restoring full throughput.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 805}

**Steps:** 12  **Tokens:** 24779 in / 1153 out  **Cost:** $0.0000  **Elapsed:** 19.4s  **Sessions:** 1
