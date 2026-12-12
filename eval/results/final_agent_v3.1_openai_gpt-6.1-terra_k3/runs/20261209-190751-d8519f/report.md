# Run 20261209-190751-d8519f

**Request:** The Johnson counter test fails. Please fix the design.

**Status:** fixed

**Summary:** Inverted the MSB feedback in rtl/johnson4.v; the original non-inverted feedback left the counter stuck at zero. The Johnson counter simulation PASSED and formal properties were PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/johnson4.v", "recovered": true}

**Steps:** 5  **Tokens:** 13517 in / 483 out  **Cost:** $0.0159  **Elapsed:** 13.8s  **Sessions:** 2
