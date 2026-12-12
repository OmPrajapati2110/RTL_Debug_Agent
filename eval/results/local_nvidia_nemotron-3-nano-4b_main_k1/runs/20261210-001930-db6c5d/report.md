# Run 20261210-001930-db6c5d

**Request:** abs_diff gives wrong answers. Check the team notes if useful, then fix the design.

**Status:** fixed

**Summary:** Fixed unsigned subtraction wrap-around issue in abs_diff RTL. Original code used a-b when a<b, causing wrap-around (e.g., 0-200=56). Changed to two's complement addition b + (~a+1) for negative case. Verified via simulation PASS and formal proof PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/abs_diff.v", "bytes": 146}

**Steps:** 12  **Tokens:** 52931 in / 5685 out  **Cost:** $0.0000  **Elapsed:** 92.2s  **Sessions:** 1
