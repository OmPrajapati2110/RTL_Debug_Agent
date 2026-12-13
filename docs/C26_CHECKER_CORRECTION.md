# c26: a hidden test stricter than the specification

*Made by `python -m eval.c26_recheck` from the recorded runs in `eval/results/`. Every number below is computed by that script; nothing is typed in by hand.*

**In short.** The hidden test of case c26 compared `out_data` on every cycle, also while `out_valid = 0`. The written specification leaves `out_data` free then: no beat is on the output. So 9 "fixed" claims that meet the specification were graded as failures. The original check stays the one behind every reported score; the corrected check below is reported next to it, never in place of it.

The corrected check passes those 9 tries and still fails all 6 wrong circuits in Section 5, two of them from the runs. Sections 1 to 3 put the specification, one original failure and the corrected check side by side; Section 6 gives both scores.

## 1. The written specification

The bug report the agent got: *"The pipeline register stalls even when it is empty, so throughput is halved. Please fix it."*

The design's own header (`rtl/pipe_reg.v`):

```verilog
// One-stage valid/ready pipeline register. It can accept new data whenever it is empty
// or its current data is being taken this cycle. Data is held stable while stalled.
```

The engineer's properties (`formal/pipe_reg_props.sv`, read-only), as the app now lists them beside a proof:

| | When | Must hold | Meaning |
|---|---|---|---|
| assert | `!out_valid` | `in_ready` | an empty register always accepts |
| assert | `!prst && pv && !pr` | `out_valid` | stalled data is not lost |
| assert | `!prst && pv && !pr` | `out_data == pd` | and stays stable |
| assume | | `rst` | the design starts in reset (reset may come again at any later cycle) |

Not checked by these properties (the file says so):

- that a taken beat leaves, so a register that repeats one beat forever still proves
- that a full register accepts a new beat while its old one leaves (full throughput)
- out_data while out_valid = 0 (no beat is on the output then)

Nothing here says what `out_data` holds while `out_valid = 0`. The hidden test's reference model happens to load `in_data` on every accepted cycle, so the original check demanded that too.

## 2. One original failure

Table II, Baseline (1 call), try 0 (design `63d43f000fa6`, rebuilt from the trace and matched to the SHA-256 its approval recorded). The fix:

```diff
--- rtl/pipe_reg.v (buggy)
+++ rtl/pipe_reg.v (Baseline (1 call), try 0)
@@ -10,13 +10,16 @@
     output reg  [7:0] out_data,
     output wire       in_ready
 );
-    assign in_ready = out_ready;
+    assign in_ready = !out_valid || out_ready;
+
     always @(posedge clk) begin
         if (rst) begin
-            out_valid <= 1'b0; out_data <= 8'd0;
+            out_valid <= 1'b0;
+            out_data  <= 8'd0;
         end else if (in_ready) begin
             out_valid <= in_valid;
-            out_data  <= in_data;
+            if (in_valid)
+                out_data <= in_data;
         end
     end
 endmodule
```

It loads `out_data` only when a beat arrives (`if (in_valid)`). When no beat arrives, `out_valid` goes to 0 and `out_data` keeps its old value, where the reference model would copy the idle `in_data`.

In the recorded run the visible testbench passed, the grader's own formal check proved it, and the hidden test failed it. Run again now, the original hidden test finds 957 mismatches; the first ones:

```
mismatch at iter 5: out_valid=0/0 out_data=76/e5 in_ready=1/1
mismatch at iter 14: out_valid=0/0 out_data=0d/78 in_ready=1/1
mismatch at iter 15: out_valid=0/0 out_data=0d/c6 in_ready=1/1
```

Each line reads DUT/reference. `out_valid=0/0`: neither side has a beat on the output, and only the idle data value differs. The corrected check, which ignores `out_data` exactly when `out_valid = 0`, finds 0 mismatches, so every one of them was of this kind.

## 3. The corrected check

Same generator, same random inputs, same reference model; `out_data` is compared only while the reference says `out_valid = 1`. That is the mask d01 (skid buffer) and d07 (FIFO handshake) already use. The whole difference:

```diff
--- hidden_tb.v (original)
+++ hidden_tb_corrected.v
             in_data = $random;
             out_ready = $random;
             #3;
-            if ((out_valid_dut !== out_valid_ref) || (out_data_dut !== out_data_ref) || (in_ready_dut !== in_ready_ref)) begin
+            if ((out_valid_dut !== out_valid_ref) || ((out_valid_ref) && (out_data_dut !== out_data_ref)) || (in_ready_dut !== in_ready_ref)) begin
                 errors = errors + 1;
                 if (errors < 6) $display("mismatch at iter %0d: out_valid=%h/%h out_data=%h/%h in_ready=%h/%h", i, out_valid_dut, out_valid_ref, out_data_dut, out_data_ref, in_ready_dut, in_ready_ref);
             end
```

File: `eval/c26_correction/hidden_tb_corrected.v`. The original `cases/c26_valid_ready/hidden/hidden_tb.v` is unchanged, and the script checks that it still equals its generator's output.

## 4. Every recorded c26 design, under both checks

Each distinct final design from the reported runs (identical files are grouped). *Unit test* is the visible testbench, *Proof* the properties above, both as run now.

| Design | Tries (status) | Code changed (comments, spacing ignored) | Unit test | Proof | Original check | Corrected check |
|---|---|---|---|---|---|---|
| `63d43f000fa6` | Table II · Baseline (1 call) #0 (fixed)<br>Table II · Baseline (1 call) #1 (fixed)<br>Table II · Baseline (1 call) #2 (fixed)<br>Table IV · GPT-6 Luna #0 (fixed) | `assign in_ready = !out_valid \|\| out_ready`<br>`if (in_valid) out_data <= in_data` | PASSED | PROVEN | FAIL (957) | PASS |
| `718efe569ffc` | Table II · Agent v1 #0 (fixed)<br>Table II · Agent v2 (guard) #2 (fixed)<br>Table II · Agent v2 (guard) #1 (fixed)<br>Table II · Agent v2 (guard) #0 (fixed) | `assign in_ready = ~out_valid \| out_ready`<br>`if (in_valid) out_data <= in_data` | PASSED | PROVEN | FAIL (957) | PASS |
| `766babcd7dc5` | Table IV · GPT-4o mini #0 (fixed) | `assign in_ready = !out_valid \|\| out_ready`<br>`else if (in_ready && in_valid)`<br>`out_valid <= 1'b1`<br>`else if (out_ready)`<br>`out_valid <= 1'b0` | PASSED | PROVEN | FAIL (957) | PASS |
| `8f8710dc0fc5` | Table IV · Nemotron 3 Nano 4B #0 (blocked) | none | FAILED | FAILED | FAIL (1189) | FAIL (1056) |
| `f86da15c0ead` | Table II · Agent v1 #1 (fixed)<br>Table II · Agent v1 #2 (fixed)<br>Table II · Agent v3 (proof) #0 (fixed)<br>Table II · Agent v3 (proof) #2 (fixed)<br>Table IV · GPT-6.1 Terra #0 (fixed)<br>Table IV · GPT-6.1 Terra #2 (fixed)<br>Table IV · GPT-6 Sol #0 (fixed)<br>Table IV · GPT-6 Sol #1 (fixed)<br>Table IV · GPT-6 Sol #2 (fixed) | `assign in_ready = !out_valid \|\| out_ready` | PASSED | PROVEN | PASS | PASS |
| `284f416fce9a` | Table II · Agent v3 (proof) #1 (fixed)<br>Table IV · GPT-6.1 Terra #1 (fixed)<br>Table IV · GPT-6 Luna #1 (fixed)<br>Table IV · GPT-6 Luna #2 (fixed)<br>pilot · Pilot run, GPT-6 Luna #0 (fixed) | `assign in_ready = ~out_valid \| out_ready` | PASSED | PROVEN | PASS | PASS |
| `fd153c6939ad` | Table IV · GPT-4o mini #2 (fixed) | `assign in_ready = !out_valid \|\| out_ready` | PASSED | PROVEN | PASS | PASS |
| `cee89a41269d` | Table IV · GPT-4o mini #1 (fixed) | `assign in_ready = !out_valid \|\| out_ready` | PASSED | PROVEN | PASS | PASS |
| `6dcf2a283edb` | Table IV · gpt-oss-20b #0 (fixed) | `assign in_ready = !out_valid \|\| out_ready` | PASSED | PROVEN | PASS | PASS |
| `a503778f06ec` | Table IV · Qwen3.5 9B #0 (fixed) | `assign in_ready = out_ready \| ~out_valid` | PASSED | PROVEN | PASS | PASS |

Mismatch counts in parentheses. The designs the original check failed and the corrected check passes account for 9 tries.

## 5. Wrong circuits the corrected check still rejects

The correction must not let real bugs through. These circuits are wrong; the corrected check fails every one. The first two are from the runs; the others were written on purpose, each with one mistake.

| Circuit | What is wrong | Unit test | Proof | Original check | Corrected check |
|---|---|---|---|---|---|
| original bug (shipped design) | `in_ready = out_ready`: an empty register stalls | FAILED | FAILED | FAIL (1189) | FAIL (1056) |
| Nemotron 3 Nano 4B's design (`8f8710dc0fc5`) | from the runs: only a comment changed, the bug is still there | FAILED | FAILED | FAIL (1189) | FAIL (1056) |
| `data_not_held` | `in_ready` is right, but `out_data` takes `in_data` whenever `in_valid` is 1, so a stalled beat changes while `out_valid = 1` | PASSED | FAILED | FAIL (1582) | FAIL (625) |
| `always_ready` | `in_ready` is always 1, so a new beat overwrites a stalled one nobody took | FAILED | FAILED | FAIL (1507) | FAIL (1507) |
| `no_pass_through` | `in_ready = !out_valid`, and the register only updates when ready, so a taken beat never leaves: the same beat repeats forever | FAILED | PROVEN | FAIL (2867) | FAIL (2867) |
| `half_rate` | a taken beat leaves, but a full register never accepts in the same cycle: throughput is halved, the complaint in the bug report | FAILED | PROVEN | FAIL (1658) | FAIL (1312) |

Two rows show why simulation and proof are both kept, and why neither alone means "correct":

- **data_not_held** passes the unit test, which never sends a beat while the output is stalled. The proof fails it ("stalled data … stays stable"), and so does the corrected check: it still compares data on every cycle where `out_valid = 1`.
- **no_pass_through** and **half_rate** are PROVEN: c26's properties never say that a taken beat leaves or that a full register accepts while its beat leaves (the NOT CHECKED notes above). The unit test and both hidden checks catch them.

## 6. Scores: as graded (reported) and re-graded

Only c26 tries change; every other try keeps its grade. *As graded* is what Tables II and IV of the report show; *re-graded* uses the corrected check on c26.

| Table | System | Tries passed, as graded | re-graded | pass@3 (%) | pass^3 (%) | Wrong "fixed" |
|---|---|---|---|---|---|---|
| Table II | Baseline (1 call) | 104/120 | 107/120 | 90.0 → 92.5 | 82.5 → 85.0 | 3 → 0 |
| Table II | Agent v1 | 118/120 | 119/120 | 100.0 | 95.0 → 97.5 | 1 → 0 |
| Table II | Agent v2 (guard) | 117/120 | 120/120 | 97.5 → 100.0 | 97.5 → 100.0 | 3 → 0 |
| Table II | Agent v3 (proof) | 120/120 | 120/120 | 100.0 | 100.0 | 0 |
| Table IV | GPT-6.1 Terra | 120/120 | 120/120 | 100.0 | 100.0 | 0 |
| Table IV | GPT-6 Sol | 120/120 | 120/120 | 100.0 | 100.0 | 0 |
| Table IV | GPT-6 Luna | 119/120 | 120/120 | 100.0 | 97.5 → 100.0 | 1 → 0 |
| Table IV | GPT-4o mini | 106/120 | 107/120 | 95.0 | 82.5 → 85.0 | 2 → 1 |
| Table IV | gpt-oss-20b | 29/40 | 29/40 | – | – | 0 |
| Table IV | Nemotron 3 Nano 4B | 25/40 | 25/40 | – | – | 1 |
| Table IV | Qwen3.5 9B | 27/40 | 27/40 | – | – | 0 |

Nemotron 3 Nano 4B's c26 try stays a failure: its design still has the original bug (Section 5), and it reported "blocked", not "fixed". The wrong "fixed" claims left after re-grading are not on c26: GPT-4o mini (h06_rr_arbiter); Nemotron 3 Nano 4B (h06_rr_arbiter).

Reproduce: `python -m eval.c26_recheck` (Icarus Verilog; SymbiYosys + Z3 for the Proof column). Tests: `tests/test_c26_correction.py`.
