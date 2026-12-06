# Run 20261202-232637-f0253b

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause: in_ready was tied directly to out_ready, so an empty register could not accept input unless the consumer was ready. Changed readiness to ~out_valid | out_ready and only update data when accepting valid input, preserving held data during stalls. Simulation reports TEST PASSED; lint also passes.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 769}

**Steps:** 5  **Tokens:** 10271 in / 568 out  **Cost:** $0.0013  **Elapsed:** 6.7s  **Sessions:** 1
