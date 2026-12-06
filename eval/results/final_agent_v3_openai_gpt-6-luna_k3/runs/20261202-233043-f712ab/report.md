# Run 20261202-233043-f712ab

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause: in_ready was tied directly to out_ready, so an empty register could not accept data while the downstream was stalled. Changed in_ready to !out_valid || out_ready. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 727}

**Steps:** 6  **Tokens:** 16542 in / 604 out  **Cost:** $0.0020  **Elapsed:** 8.9s  **Sessions:** 1
