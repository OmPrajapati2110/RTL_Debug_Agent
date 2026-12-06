# Run 20261202-232823-7e8394

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition: when the final 1 completes 1011, the suffix '11' preserves the valid prefix '1' (S1); when x=0, suffix '10' preserves S2. This enables overlapping detections. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 843}

**Steps:** 6  **Tokens:** 17970 in / 740 out  **Cost:** $0.0022  **Elapsed:** 10.5s  **Sessions:** 1
