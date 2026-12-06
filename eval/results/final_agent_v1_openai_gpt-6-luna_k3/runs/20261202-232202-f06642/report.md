# Run 20261202-232202-f06642

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** Root cause was in_ready being tied directly to out_ready, so an empty register could not accept data unless the consumer was ready. Changed it to assert when the register is empty or the current item is being consumed, and only update out_data on a valid input. Simulation reports TEST PASSED; lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 769}

**Steps:** 5  **Tokens:** 10277 in / 574 out  **Cost:** $0.0013  **Elapsed:** 6.7s  **Sessions:** 1
