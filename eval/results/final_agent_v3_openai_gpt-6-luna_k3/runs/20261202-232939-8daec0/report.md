# Run 20261202-232939-8daec0

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** The delay line used blocking assignments, causing all three stages to update in one clock event and collapsing the latency to one cycle. Changed the clocked pipeline assignments to nonblocking. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 412}

**Steps:** 6  **Tokens:** 16827 in / 550 out  **Cost:** $0.0020  **Elapsed:** 8.5s  **Sessions:** 1
