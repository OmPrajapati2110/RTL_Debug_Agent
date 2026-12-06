# Run 20261202-233043-256c5f

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause: in_ready was tied directly to out_ready, preventing an empty register from accepting data when the downstream was not ready. Updated it to out_ready OR not out_valid. The testbench now reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 726}

**Steps:** 6  **Tokens:** 16691 in / 618 out  **Cost:** $0.0020  **Elapsed:** 8.8s  **Sessions:** 1
