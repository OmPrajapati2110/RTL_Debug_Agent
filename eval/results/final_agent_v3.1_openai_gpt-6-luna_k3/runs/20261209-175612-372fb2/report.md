# Run 20261209-175612-372fb2

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** The delay line used blocking assignments in its clocked process, causing every stage to capture the newly assigned value in the same edge and reducing latency to one cycle. Replaced the stage assignments with nonblocking assignments. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 388}

**Steps:** 6  **Tokens:** 17130 in / 507 out  **Cost:** $0.0020  **Elapsed:** 9.0s  **Sessions:** 1
