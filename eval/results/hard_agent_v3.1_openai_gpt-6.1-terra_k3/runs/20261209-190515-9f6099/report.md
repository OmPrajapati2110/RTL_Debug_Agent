# Run 20261209-190515-9f6099

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Widened the wrap offset from 3 to 4 bits; its truncation caused WRAP16 addresses to repeat after eight words. The existing unit test omitted WRAP16. Unit simulation PASSED, exhaustive aligned-address regression failed on the original and PASSED on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 6  **Tokens:** 24818 in / 1422 out  **Cost:** $0.0319  **Elapsed:** 24.4s  **Sessions:** 1
