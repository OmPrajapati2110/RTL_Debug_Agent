# Simulation and verification

This page answers the professor's two review questions: how the simulation works, and what verification the agent does.

## How simulation works

| Step | What happens |
|---|---|
| 1 | The agent calls `run_simulation(testbench)` on the MCP server. It never runs a shell. |
| 2 | The server refuses design files that use `$system`, `$fopen` and similar host-touching tasks. |
| 3 | Icarus Verilog compiles `rtl/*.v` + the chosen `tb/*.v` (`iverilog -g2012`) and runs it (`vvp`), with a 10-second limit. |
| 4 | The result is PASSED / FAILED / TIMEOUT / UNKNOWN (from the testbench's `TEST PASSED` / `TEST FAILED` line) plus the log. |
| 5 | The log is wrapped as untrusted data and screened for planted instructions before the model sees it. |

**Why Icarus?** Free, one-command install (`brew install icarus-verilog`), enough for these designs, and it runs the same on the professor's machine. The simulator sits behind one tool, so Verilator (faster, coverage) or a commercial simulator (VCS, Xcelium, Questa) would only change that tool.

## Verification ladder (agent v3)

| Level | Check | Who decides | Tool |
|---|---|---|---|
| 1 | Visible testbench passes after the last approved write | server + v2 guard | `run_simulation` |
| 2 | Waveform evidence explains the bug (cycle-by-cycle values) | agent | `read_waveform` |
| 3 | Formal proof: the engineer's assertions hold for **every** input sequence the assumptions allow, and nothing more | server + v3 guard | `run_formal` (SymbiYosys + Z3) |
| 4 | Agent-written regression test fails on the original design and passes on the fix | server | `add_regression_test` |
| grader | Hidden randomized reference test + independent formal re-check | grader only | `eval/grader.py` |

In v3, where `formal/*_props.sv` exists, `finish("fixed")` is rejected until the simulation passed **and** `run_formal` returned PROVEN after the last write.

## Example: the BCD counter (case c01)

`read_waveform` on the buggy design shows the counter reaching 10:

```
 cycle |  carry |    exp |      q |    rst
    10 |      0 |      8 |      8 |      0
    11 |      1 |      9 |      9 |      0
    12 |      0 |      0 |     10 |      0      <- should wrap to 0
```

`run_formal` on the buggy design: **FAILED**, assertion `q == ((pq == 4'd9) ? 4'd0 : pq + 4'd1)` (counts 0..9 and wraps), counterexample q = 9 → 10 at step 11.
After the one-line fix: **PROVEN** in about a second.

## What a proof shows, and what it does not

PROVEN means: every `assert` in the properties file holds at every cycle, for every input sequence the file's `assume` statements allow. It says nothing about behaviour no assertion states. So the tool result and the app show, beside every proof result, the assertions, the assumptions and the file's `NOT CHECKED:` notes (`rtl_agent/props_info.py`). A simulation pass is weaker in a different way: it covers only the inputs that were tried.

d01 (skid buffer), the demo case: 5 assertions (no beat lost or duplicated; the skid fills only behind a valid output; stalled data holds; a pass-through beat comes out next; a parked beat comes out next), under 2 assumptions (it starts in reset; the sink never stalls one beat for more than 5 cycles). Not checked: longer stalls, and `out_data` while `out_valid = 0`.

c26 shows why both kinds of evidence are kept. Its properties PROVE two wrong designs, one that repeats a beat forever and one that halves throughput, because no assertion says a taken beat leaves; the unit test catches both. And a design that moves stalled data passes the unit test, but the proof fails it. See [C26_CHECKER_CORRECTION.md](C26_CHECKER_CORRECTION.md), section 5.

## Properties

35 of the 36 fixable designs have properties (`cases/props_existing.py`, `cases/cases_extra.py`); c06 (ALU) is checked by simulation only because the solver stalls on it in our setup.
Combinational designs are proved at depth 2, sequential ones by k-induction over 20 cycles with a reset assumption.
`python cases/check_cases.py` confirms every property is PROVEN on the fixed design and FAILS on the buggy one.

## Install the formal tools

```bash
bash scripts/setup_formal_mac.sh     # free OSS CAD Suite into ~/oss-cad-suite (no admin rights)
```

Without them, `run_formal` returns UNAVAILABLE and v3 falls back to the v2 rules, so nothing breaks.

## Not done yet (future work)

| Item | Why later |
|---|---|
| Coverage reports with Verilator | Shows which lines the tests never exercised; needs a second simulator flow |
| SystemVerilog assertions / UVM | Needs a commercial simulator for full support |
| Agent-written properties | Risky: an agent could write weak properties that always pass; needs a review step |
