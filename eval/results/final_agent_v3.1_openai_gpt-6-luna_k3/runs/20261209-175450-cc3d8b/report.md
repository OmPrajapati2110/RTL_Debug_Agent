# Run 20261209-175450-cc3d8b

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the FSM overlap bug in rtl/seq1011.v: from S3, input 0 now transitions to S2, preserving the suffix '10' as a valid prefix. The simulation reports TEST PASSED, and formal verification reports PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 840}

**Steps:** 6  **Tokens:** 16758 in / 705 out  **Cost:** $0.0020  **Elapsed:** 10.2s  **Sessions:** 1
