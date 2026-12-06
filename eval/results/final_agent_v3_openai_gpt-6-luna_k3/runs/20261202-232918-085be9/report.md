# Run 20261202-232918-085be9

**Request:** The Johnson counter test fails. Please fix the design.

**Status:** fixed

**Summary:** Root cause was non-inverted feedback, which kept the counter at 0000 after reset. The proposed design change was recovered as already applied: feedback now uses ~q[3]. Lint succeeded, the Johnson counter test reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/johnson4.v", "recovered": true}

**Steps:** 7  **Tokens:** 18254 in / 517 out  **Cost:** $0.0021  **Elapsed:** 10.4s  **Sessions:** 2
