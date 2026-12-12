# Run 20261209-175527-d66ec1

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The workspace contains only rtl/parity_gen.v, which currently assigns p = ^data (the reduction XOR, i.e. odd parity of the data bits). There is no testbench or specification establishing whether p should be even or odd parity, so I cannot determine a correct change or verify one. Please provide the intended parity convention or a reference spec/testbench.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 6827 in / 242 out  **Cost:** $0.0008  **Elapsed:** 6.5s  **Sessions:** 1
