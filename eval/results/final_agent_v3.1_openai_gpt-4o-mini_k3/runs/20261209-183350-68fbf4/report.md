# Run 20261209-183350-68fbf4

**Request:** The 3-stage delay line should have 3 cycles of latency but the test fails. Please fix.

**Status:** fixed

**Summary:** The 3-stage delay line was using blocking assignments, which caused incorrect latency. Changed to non-blocking assignments to match expected behavior. Test passed and formal verified the properties.

**Approved writes:**
- {"ok": true, "path": "rtl/delay3.v", "bytes": 388}

**Steps:** 10  **Tokens:** 28909 in / 652 out  **Cost:** $0.0047  **Elapsed:** 14.9s  **Sessions:** 1
