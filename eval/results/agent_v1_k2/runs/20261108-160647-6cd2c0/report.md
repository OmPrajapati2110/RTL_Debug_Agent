# Run 20261108-160647-6cd2c0

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The priority encoder was returning the lowest set bit instead of the highest because the logic overwrote idx each time a set bit was encountered. Fixed by making it only update idx when valid is first set to 1, which ensures the highest-index bit sets idx and valid.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 372}

**Steps:** 8  **Tokens:** 18411 in / 4547 out  **Cost:** $0.0000  **Elapsed:** 91.4s  **Sessions:** 1
