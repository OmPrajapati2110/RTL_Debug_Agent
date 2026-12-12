# Run 20261209-190625-cde76c

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition on 0 to preserve the overlapping 10 prefix. Simulation passed, formal properties proven, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 5  **Tokens:** 12992 in / 612 out  **Cost:** $0.0161  **Elapsed:** 14.4s  **Sessions:** 1
