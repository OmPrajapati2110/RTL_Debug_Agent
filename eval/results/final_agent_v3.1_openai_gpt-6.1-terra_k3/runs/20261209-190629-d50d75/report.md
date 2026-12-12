# Run 20261209-190629-d50d75

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition on 0 to preserve the overlapping 10 prefix. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 5  **Tokens:** 12938 in / 593 out  **Cost:** $0.0159  **Elapsed:** 13.2s  **Sessions:** 1
