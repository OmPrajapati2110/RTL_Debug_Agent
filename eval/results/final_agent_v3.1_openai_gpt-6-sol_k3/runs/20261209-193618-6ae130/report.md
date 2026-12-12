# Run 20261209-193618-6ae130

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** Changed the three pipeline updates to nonblocking assignments so each stage captures the previous stage's value. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 388}

**Steps:** 5  **Tokens:** 13086 in / 511 out  **Cost:** $0.0313  **Elapsed:** 7.6s  **Sessions:** 1
