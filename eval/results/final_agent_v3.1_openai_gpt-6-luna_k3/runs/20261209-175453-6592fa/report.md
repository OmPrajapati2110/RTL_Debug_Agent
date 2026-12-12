# Run 20261209-175453-6592fa

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the FSM's S3 transition for x=0: it now returns to S2 rather than S0, retaining the '10' suffix after observing 1010 and preventing missed overlapping 1011 detections. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 839}

**Steps:** 6  **Tokens:** 16715 in / 709 out  **Cost:** $0.0020  **Elapsed:** 9.7s  **Sessions:** 1
