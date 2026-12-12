# Run 20261209-185550-831dc8

**Request:** The clamp turns every negative number into +50. Please fix it.

**Status:** fixed

**Summary:** Negative values were misinterpreted as unsigned; made input signed and used signed comparisons. Formal proof confirms correctness.

**Approved writes:**
- {"ok": true, "path": "rtl/clamp50.v", "bytes": 284}

**Steps:** 11  **Tokens:** 21075 in / 1038 out  **Cost:** $0.0000  **Elapsed:** 17.6s  **Sessions:** 1
