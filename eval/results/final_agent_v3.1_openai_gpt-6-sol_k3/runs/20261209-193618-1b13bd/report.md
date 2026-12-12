# Run 20261209-193618-1b13bd

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** Changed the three pipeline assignments to nonblocking so data advances one stage per clock instead of passing through all stages at once. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 388}

**Steps:** 6  **Tokens:** 16123 in / 531 out  **Cost:** $0.0376  **Elapsed:** 11.3s  **Sessions:** 1
