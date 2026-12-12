# Run 20261209-190628-0ed773

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed S3's transition on 0 to retain the overlapping 10 prefix. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 5  **Tokens:** 14006 in / 615 out  **Cost:** $0.0171  **Elapsed:** 15.1s  **Sessions:** 1
