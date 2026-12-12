# Run 20261209-193617-9bef3b

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** Changed the three pipeline assignments to nonblocking so each stage advances one cycle at a time. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 388}

**Steps:** 5  **Tokens:** 14083 in / 495 out  **Cost:** $0.0331  **Elapsed:** 9.1s  **Sessions:** 1
