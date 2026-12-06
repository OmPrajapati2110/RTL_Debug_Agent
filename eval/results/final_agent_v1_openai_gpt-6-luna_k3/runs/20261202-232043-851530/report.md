# Run 20261202-232043-851530

**Request:** Make the parity module correct.

**Status:** needs_info

**Summary:** The only workspace file is rtl/parity_gen.v; there is no testbench or specification. The module currently assigns p = ^data, which produces the XOR reduction (the bit needed to make the combined data-plus-parity have even parity), but the intended parity convention is unknown. The user could not clarify, so I made no changes and could not run a simulation.

**Approved writes:**
- none

**Steps:** 5  **Tokens:** 5013 in / 259 out  **Cost:** $0.0006  **Elapsed:** 4.8s  **Sessions:** 1
