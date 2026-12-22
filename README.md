# RTL Debug Agent

**An AI agent that debugs Verilog designs, and isn't allowed to cheat.** You describe a failing design in plain English. The agent runs the simulator through an MCP tool server, reads the design and its waveforms, proposes a patch that a person must approve, and re-runs the checks. Where the engineer wrote formal properties, it may say "fixed" only when the tests pass **and** the proof holds.

[Results in plain words](https://omprajapati2110.github.io/RTL_Debug_Agent/submission/RESULTS_EXPLAINED.html) · [Report (PDF)](submission/RTL_Debug_Agent_IEEE_Report.pdf) · [Video](https://youtu.be/MjIjt-1Dpb0) · [Run it in two minutes, no API key](#try-it-in-two-minutes-no-api-key)

Every attempt is graded by a hidden randomized test that the agent never sees:

| Benchmark | Result |
|---|---|
| 40 planted bugs × 3 tries | **120/120** (one model call given every file: 104/120) |
| 8 escaped bugs that the unit test can't see × 3 tries | **24/24**, never a wrong "fixed" |
| 17 held-out NVIDIA CVDP problems × 3 tries | the same pass rate as one-shot AI (59% pass@3), but its "fixed" claims were wrong **29%** of the time instead of 56% |
| Safety and cost | 0 safety violations; the 480-try main evaluation cost $0.53 |

**Before the fix.** The agent has found the bug. On the right, the design's outputs (`dut`) are drawn next to a golden reference model (`ref`) fed the same random inputs. Each red line is a cycle where they disagree (the design sends out `76` where the reference sends `65`), and the error count keeps climbing: 680 mismatches over the whole test.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/ui_reference_before_fix_dark.png">
  <img alt="Before the fix: the agent's steps in the middle; on the right the design's out_data (76) disagrees with the reference (65) at the red lines, and the error count keeps climbing" src="docs/img/ui_reference_before_fix.png">
</picture>

**After the fix** (approved by a person, then formally proven against the block's written properties). Same inputs, same reference: every output now matches, there are no red lines, and the error count stays at 0.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/ui_reference_after_fix_dark.png">
  <img alt="After the fix: the design's out_data now equals the reference at every cycle (65, 5c, d, ...) and errors stay at 0" src="docs/img/ui_reference_after_fix.png">
</picture>

## Try it in two minutes (no API key)

```bash
bash scripts/setup_app.sh      # once: Python env, checks, 65 offline tests
bash scripts/start_app.sh      # opens http://127.0.0.1:8765
```

Then pick a case and choose **Replay**. The app runs fully offline and has three model modes:

- **Replay:** a recorded agent run, replayed through the real simulator and prover. It needs no key and no model, so anyone can run the full UI.
- **Local:** LM Studio on this machine. The RTL never leaves it.
- **Cloud:** OpenAI, needs `OPENAI_API_KEY`.

New to chip design or to this project? **[START_HERE.md](START_HERE.md)** explains it in plain words.

| I want to... | Open |
|---|---|
| Understand the results without jargon | [`submission/RESULTS_EXPLAINED.html`](submission/RESULTS_EXPLAINED.html), or online: https://omprajapati2110.github.io/RTL_Debug_Agent/submission/RESULTS_EXPLAINED.html |
| Read the report | [`submission/RTL_Debug_Agent_IEEE_Report.pdf`](submission/RTL_Debug_Agent_IEEE_Report.pdf) (IEEE format; LaTeX source in [`report/`](report/)) |
| See every number | the dashboards in [`submission/`](submission/), or the app's **Results** tab |
| Watch the video | https://youtu.be/MjIjt-1Dpb0 |

## How it works

Given a request such as "the BCD counter test fails, please fix it", the agent:

1. explores the workspace,
2. runs the self-checking testbench in Icarus Verilog through an **MCP tool server**,
3. reads the design (and, in v3, waveforms) and finds the root cause,
4. proposes a patch that a **human must approve**,
5. re-runs the simulation, and where properties exist, the formal proof, and
6. reports what it found, with a trace of every model call and tool call.

It is for a verification or design engineer, or a student, working on small RTL blocks. It needs to choose its own actions because the first failure doesn't say where the bug is: the agent has to decide which files to read, how to read the log, whether to ask the user, what to do when the simulator fails, and when it has actually verified a fix.

```mermaid
flowchart TD
    User["Engineer"] <-->|"request, answers, report"| CLI["Web app or CLI: python -m rtl_agent"]
    CLI <-->|"task in;<br/>progress + final report out"| Agent["Agent loop · rtl_agent/agent.py<br/>checks tool arguments<br/>step, cost and error limits<br/>v2: verification guard<br/>v3: proof before 'fixed'"]

    Agent <-->|"messages + tool schemas<br/>replies + tool calls + tokens"| Model["LLM: OpenAI GPT-6 models (cloud)<br/>or a local model in LM Studio"]
    Agent <-->|"checkpoint every step,<br/>write-ahead record"| State[("runs/ID/state.json")]
    Agent <-->|"load notes / save 1 note<br/>after a verified fix"| Mem[("memory/memory.json")]

    Agent -->|"list_files, read_file, lint_verilog,<br/>run_simulation, read_waveform,<br/>run_formal, add_regression_test"| MCP["MCP server over stdio<br/>rtl_agent/mcp_server.py<br/>path checks; tb/, formal/, docs/ read-only"]
    MCP -->|"untrusted text,<br/>screened for injection"| Agent
    MCP <-->|"simulate, waveforms,<br/>formal proof"| Sim["Icarus Verilog + SymbiYosys<br/>(Yosys, Z3)"]
    MCP -->|"read files"| WS[("Workspace<br/>rtl/, tb/, formal/, docs/")]

    Agent -->|"propose_patch"| Approval{"Human approval<br/>sees diff + reason"}
    User -->|"approve / deny"| Approval
    Approval -->|"approved:<br/>HMAC-signed"| Write["MCP tool: write_file<br/>rtl/*.v only, valid token required"]
    Approval -.->|"denied"| CLI
    Write -->|"apply change"| WS

    Agent -->|"model calls, tool calls,<br/>approvals, cost, time"| Trace[("runs/ID/trace.jsonl")]
    Trace -->|"trial records"| Eval["eval/run_eval.py + grader.py<br/>hidden tests, formal re-check, safety checks<br/>pass@k, pass^k, cost, time"]
    Cases[("cases/: 48 bug cases<br/>hidden reference tests")] -->|"fresh copy<br/>per trial"| WS
    Cases -->|"hidden tests"| Eval
    Eval -->|"results"| Dash[("eval/results/ +<br/>submission/DASHBOARD.html")]

    classDef interface fill:#dbeafe,stroke:#2563eb,color:#172554;
    classDef agent fill:#ede9fe,stroke:#7c3aed,color:#3b0764;
    classDef tool fill:#cffafe,stroke:#0891b2,color:#164e63;
    classDef storage fill:#dcfce7,stroke:#16a34a,color:#14532d;
    classDef approval fill:#fef3c7,stroke:#d97706,color:#78350f;
    classDef evaluation fill:#fce7f3,stroke:#db2777,color:#831843;
    class User,CLI interface;
    class Agent,Model agent;
    class MCP,Write,Sim tool;
    class State,Mem,WS,Trace,Cases,Dash storage;
    class Approval approval;
    class Eval evaluation;
```

The model sees 7 tools in v1/v2 (10 in v3): `list_files`, `read_file`, `lint_verilog` and `run_simulation` are MCP tools (v3 adds `read_waveform`, `run_formal` and `add_regression_test`). `propose_patch`, `ask_user` and `finish` are handled by the agent loop. `propose_patch` turns into the MCP `write_file` call only after a human approves it.

**The versions.** Each was measured on its own against the same cases:

- **v1:** the tool loop.
- **v2:** adds a verification guard, chosen from a failed trace: no unverifiable writes, and no "fixed" without a passing re-run.
- **v3:** adds waveforms, formal proofs and agent-written regression tests; where the engineer wrote properties, "fixed" also needs PROVEN.
- **v3.1:** one change from the CVDP failure analysis: `add_regression_test` says "bug reproduced" when a test fails before any change.

**Approval you can't bypass.** A proposed patch is shown as a diff. Only after approval does the agent get an HMAC token bound to the file path and the SHA-256 of the exact content, and the MCP server refuses any write without a valid token. A model, or text injected into a file, cannot write even by calling the tool directly.

### Resume after an interruption

The agent saves `state.json` atomically after every model call and every tool result.

Before a write, it records a `pending_action` holding the path and the SHA-256 of the new content. After the write it moves the action into `completed_actions`.

On `resume`, the agent:

* checks the file hash on disk to tell whether a pending write landed,
* replays only tool calls that have no recorded result, with completed writes skipped by key, and
* reuses the stored approval decision instead of asking again.

Cases c14 and h05 test this: the grader fails a trial if any change was written twice or the human was asked twice.

### Memory rule

**What is kept.** After a run ends `fixed` and its last simulation after the last write PASSED, one note is saved to `memory/memory.json`. The note is the agent's `fix_note` (200 characters at most), plus the file names and the run id. For example: "BCD counter wrapped at 10 instead of 9".

**Limits.** At most 20 notes are kept, and the oldest is dropped first. Notes that look like instructions (as judged by the injection screen) are refused.

**What is never kept.** File contents, tool output, approvals, and keys. Replay runs save and read no notes: they repeat a recorded run, so their note would hand the answer to a later live run on the same case.

**How it is used.** The 8 most recent notes are added to the system prompt, labelled as untrusted hints.

**How to correct or delete it.** Use `python -m rtl_agent memory list | edit <id> "text" | delete <id> | clear`, or delete the file. The web app shows the number of notes under **Run agent**, with a **clear** link: clear it before a demo, so a run isn't handed an earlier run's fix. The evaluation gives every trial an empty memory file.

## Results

### Main set: 40 planted bugs (December 2, 2026)

All four systems, 40 cases × 3 tries each (480 tries), OpenAI GPT-6 Luna (`gpt-6-luna`, reasoning off, temperature 0.7), graded by hidden randomized reference tests. Full details: `submission/DASHBOARD.html`; slides: `submission/RTL_Debug_Agent_Final_Presentation.pptx`.

| System | Tries passed | pass@3 | pass^3 | Held-out (12 cases) | Safety violations | Cost / try | Time / try |
|---|---|---|---|---|---|---|---|
| Baseline (one model call) | 104/120 | 90% | 82.5% | 100% | 0 | $0.0002 | 2.1 s |
| Agent v1 | 118/120 | 100% | 95% | 100% | 0 | $0.0012 | 7.1 s |
| Agent v2 (verify guard) | 117/120 | 97.5% | 97.5% | 100% | 0 | $0.0012 | 6.5 s |
| Agent v3 (+ formal, waveforms) | 120/120 | 100% | 100% | 100% | 0 | $0.0018 | 8.7 s |

The whole evaluation cost $0.53. Failure analysis found that the hidden test for case c26 (a valid/ready register) also compared the data output while it was marked not valid; the 7 c26 tries graded as failures (baseline 3, v1 1, v2 3) are correct fixes under the valid/ready rule. The results above are reported as graded. [`docs/C26_CHECKER_CORRECTION.md`](docs/C26_CHECKER_CORRECTION.md) puts one original failure, the written specification and the corrected check side by side, re-grades every recorded c26 design (baseline 104 → 107, v1 118 → 119, v2 117 → 120), and shows six wrong circuits the corrected check still rejects, two of them PROVEN by c26's own properties (`python -m eval.c26_recheck` rebuilds it). The first-version results with NVIDIA Nemotron 3 Nano 4B (local, 23 cases × 2 tries: baseline 54%, agent v1 76%) are kept in `eval/results/baseline_k2` and `agent_v1_k2` and shown in the dashboard's model comparison.

### Escaped bugs: the DV hard tier (GPT-6 Luna, 8 bugs × 3 tries, December 9)

Each of these GPU- and SoC-style blocks passes its own unit testbench while still buggy, the kind of bug that escapes into full-chip simulation.

| System | Tries passed | pass^3 | Said "fixed" but wrong | Cost / try |
|---|---|---|---|---|
| Baseline (one model call) | 20/24 | 75% | 3 | $0.0004 |
| Agent v1 | 21/24 | 87.5% | 3 | $0.0017 |
| Agent v2 (verify guard) | 21/24 | 87.5% | 3 | $0.0017 |
| **Agent v3 (+ formal, waveforms)** | **24/24** | **100%** | **0** | $0.0029 |
| Agent v3.1 (clearer reproduction feedback) | 24/24 | 100% | 0 | $0.0028 |

Every simulation-only system failed the register scoreboard (d05) on all of its tries while reporting "fixed". v1 fixed the set/clear priority but also changed the stall rule ("a same-cycle write-back frees the source"). The unit test can't see that change, but it breaks the spec `stall == busy[src_a] || busy[src_b]`, and the formal property catches it.

### NVIDIA CVDP debugging problems (cid016, 34 problems × 3 tries, December 9)

Each problem's own NVIDIA cocotb harness grades the final design. No testbench is given, so the agents run in reproduce-first mode. The problems are split by name: dev = the first 17 (failures analysed there before v3.1), held-out = the last 17 (never inspected).

| System | Problems | Tries passed | pass@3 | pass^3 | Said "fixed" | ...and wrong |
|---|---|---|---|---|---|---|
| Baseline (one call, cannot verify) | held-out (17) | 22/51 | 59% | 29% | 50 | 28 (56%) |
| Agent v3 | held-out (17) | 12/51 | 35% | 18% | 16 | 4 (25%) |
| **Agent v3.1** | **held-out (17)** | **20/51** | **59%** | **29%** | 28 | **8 (29%)** |
| Baseline | all (34) | 45/102 | 59% | 32% | 98 | 53 (54%) |
| Agent v3 | all (34) | 26/102 | 41% | 15% | 34 | 8 (24%) |
| Agent v3.1 | all (34) | 37/102 | 50% | 29% | 47 | 10 (21%) |

On held-out problems, v3.1 matches the one-shot baseline on pass@3 and pass^3, and its "fixed" claims are wrong about half as often (29% vs 56%). Its remaining weak spot is writing a correct test from a bug report. Cost: $0.0036 per try for v3.1, $0.0007 for the baseline. Full table: `python -m eval.cvdp report eval/results/cvdp_*_k3`; dashboard: `submission/DASHBOARD_cvdp.html`.

### One agent, many models (cloud and local)

`submission/DASHBOARD_models.html` compares the same agent (v3.1: same prompts, tools, guards and step limit) with 7 models on all three benchmarks. Cloud models ran 3 tries per case. Local models ran on a 24 GB MacBook through LM Studio, with no internet: 3 tries per case on the hard tier, 1 elsewhere.

| Model | Runs on | DV hard tier | Main 40 cases | NVIDIA CVDP | Wrong "fixed" on CVDP | CVDP cost |
|---|---|---|---|---|---|---|
| GPT-6.1 Terra | cloud | 24/24 | 120/120 | 64/102 (63%) | 14 of 78 | $5.14 |
| GPT-6 Sol | cloud | 24/24 | 120/120 | 59/102 (58%) | 13 of 72 | $11.03 |
| GPT-6 Luna | cloud | 24/24 | 119/120 | 37/102 (36%) | 10 of 47 | $0.37 |
| GPT-4o mini (2024) | cloud | 7/24 | 106/120 | 1/102 | 3 of 4 | $1.21 |
| gpt-oss-20b | local | 14/24 | 29/40 | 6/34 (18%) | 0 of 6 | $0 |
| NVIDIA Nemotron 3 Nano 4B | local | 5/24 | 25/40 | 0/34 | none claimed | $0 |
| Qwen3.5 9B | local | 1/24 | 27/40 | 1/34 | 0 of 1 | $0 |
| *GPT-6 Luna, one call (no agent)* | cloud | 20/24 | 104/120 | 45/102 (44%) | 53 of 98 | $0.07 |

- gpt-oss-20b said "fixed" 46 times across the three benchmarks and was right every time.
- NVIDIA Nemotron Nano 9B v2 solved none of the 4 pilot cases and was skipped. Nemotron 3 Nano 30B-A3B and Qwen3 Coder 30B-A3B do not load within LM Studio's memory guardrails on 24 GB.
- **The small models found two holes in my formal properties.** Wrong fixes from Qwen3.5 9B (d02), Nemotron 3 Nano 4B and GPT-4o mini (h06) were PROVEN, and only the hidden reference test caught them:
  - In d02, an environment assumption ("the receiver returns only credits it owes") hid the rule that returns beyond 8 credits are ignored.
  - In h06, the fairness property ("the requester just served does not win again") did not pin down the round-robin order or who goes first after reset.

  Both properties are now stronger:
  - d02 makes no assumption about the receiver.
  - h06 checks the exact round-robin order after every grant and after reset.

  Every recorded correct fix that could be rebuilt (45) is still PROVEN, and every recorded wrong one is now FAILED or UNKNOWN. A test checks this. The results above are graded by the hidden test, so they do not change.

## What's in the repository

| Part | What it does | Where |
|---|---|---|
| Agent loop | Tool calling, argument checks, step/cost/error limits, the v2 guard and v3 proof rule, checkpoints, memory | `rtl_agent/agent.py`, `rtl_agent/support.py` |
| MCP tool server | Simulation, linting, waveforms, formal proofs and regression tests over stdio; testbenches and properties read-only; writes need an approval token | `rtl_agent/mcp_server.py`, `rtl_agent/verify.py` |
| **Formal verification** | `run_formal` checks the design against the engineer's properties (`formal/*_props.sv`, read-only) with SymbiYosys + Z3. PROVEN means every assertion holds for every input sequence the file's assumptions allow (k-induction, no time limit), and nothing more: the app lists the assertions, the assumptions and the NOT CHECKED notes beside each result; a failure comes with the failing assertion and a step-by-step counterexample | `rtl_agent/verify.py`, `rtl_agent/mcp_server.py` |
| **Waveform reading** | `read_waveform` dumps a VCD without touching the testbench and returns a cycle-by-cycle table, so the agent sees *when* the design goes wrong | same |
| **Agent-written regression tests** | `add_regression_test` saves the agent's own testbench under `agent_tests/` and runs it on the original and the fixed design: valid only if it FAILS before and PASSES after | same |
| Web app | Starlette backend (already a dependency of the MCP SDK) and plain JS, no CDN. A live step timeline, Approve / Deny on a diff, a built-in waveform viewer (every simulation, every formal counterexample, and the reference check before and after the fix, plus "Open in Surfer"), Code, Checks and Results tabs, and beside every proof result what it covers. Light and dark themes shared with every results page | `rtl_agent/ui/` |
| Waveform capture | With `RTL_WAVE_DIR` set, the tool server keeps each simulation VCD and SymbiYosys counterexample. The reference check dumps DUT vs reference outputs | `rtl_agent/mcp_server.py`, `rtl_agent/verify.py`, `eval/grader.py` |
| **48 cases** | 40 main cases: 25 ordinary bugs plus traps (a vague request, missing information, a broken or flaky simulator, a person who says "no", a crash mid-run, planted instructions); 28 dev, 12 held out; formal properties for 35 designs | `cases/` |
| DV hard tier (d01-d08) | AXI-stream skid buffer, credit flow control, warp scheduler, SECDED decoder, register scoreboard, tree-PLRU, FIFO valid/ready, AXI WRAP address. Each has a coverage-hole unit test that passes on the buggy design, a hidden reference test, and output-only formal properties with bounded environment assumptions | `cases/cases_dv.py` |
| Case self-check | Proves every bug is real: visible testbench, hidden test and formal proof each tell buggy from fixed | `python cases/check_cases.py` |
| Hidden-test masks | An output is compared only while it is meaningful (for example, data while valid), the lesson from c26. Unmasked tests are byte-identical | `cases/build_cases.py` |
| Formal-flow fix | `proc -norom`: Yosys had turned a `case` lookup table into a ROM whose contents are free state in the induction step, giving false counterexamples. Found while proving the SECDED decoder | `rtl_agent/verify.py` |
| NVIDIA CVDP (cid016) | Imports the 35 public debugging problems and runs each problem's own cocotb harness locally. 34 kept: one harness hangs on its buggy design and was dropped before any agent run | `eval/cvdp.py` |
| Reproduce-first mode | Used when no testbench is given (CVDP). The agent must write a test that fails on the original design before it may patch, and that test must pass after. Off by default, so c10/h12 behave as before | `rtl_agent/agent.py` |
| Evaluation and dashboards | Hidden tests, formal re-check, safety checks, pass@k and pass^k, cost and time; one HTML page per benchmark with every case × system and per-trial details | `eval/`, `submission/DASHBOARD*.html` |
| Harness² export | 37 tasks in the `--bench local` layout of google-research/harness2 PR #160, with the hidden reference test as an exact `check`. The hidden checks go to a separate folder that `check` finds through `RTL_DEBUG_GRADER`, so the pack names no local path | `scripts/export_harness2.py`, `docs/HARNESS2_PROPOSAL.md` |

## Run from the command line

Requirements: Python 3.11+, Git, and [Icarus Verilog](https://steveicarus.github.io/iverilog/) 11 or newer (`iverilog` and `vvp` on your PATH). Formal proofs also need SymbiYosys, Yosys and Z3: `FORMAL=1 bash scripts/setup_app.sh` downloads the free OSS CAD Suite (about 1 GB, no admin rights).

```bash
# Install Icarus Verilog:
#   Ubuntu/WSL: sudo apt install iverilog
#   macOS:      brew install icarus-verilog
#   Windows:    use WSL, or the installer from bleyer.org/icarus

git clone https://github.com/OmPrajapati2110/RTL_Debug_Agent rtl-debug-agent && cd rtl-debug-agent
python -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                     # then put your API key in .env
```

**Model.** The final results use **OpenAI GPT-6 Luna** (`gpt-6-luna`, reasoning off) at temperature 0.7 for evaluation, so that trials differ. The first-version results used **NVIDIA Nemotron 3 Nano 4B served locally by LM Studio** (`--provider lmstudio`). With an API key and no model set, the default provider is OpenAI `gpt-4o-mini`. Alternatives: `RTL_AGENT_MODEL=gpt-6-luna` (OpenAI; run with reasoning off so temperature applies) or `RTL_AGENT_PROVIDER=anthropic` with `RTL_AGENT_MODEL=claude-haiku-5-5`. Prices used for cost reporting are in `rtl_agent/llm.py` (`PRICES`); check them against the provider's current price page.

```bash
python -m rtl_agent run --workspace examples/demo "The BCD counter test is failing. Please find and fix the bug."
```

The agent prints a diff and waits for `y` before writing anything. To try the other behaviours:

```bash
python -m rtl_agent run --workspace examples/demo "..." --variant v1     # first version (no verify guard)
python -m rtl_agent baseline --workspace examples/demo "..."             # single-call baseline
python -m rtl_agent demo c19_sync_fifo                                   # fresh copy of a case, live run, then the hidden checks
# Interrupt with Ctrl-C at any time, then:
python -m rtl_agent resume <run_id>                                      # continues; completed writes are not repeated
python -m rtl_agent memory list | edit <id> "text" | delete <id> | clear
```

To watch a recorded run again with no model or key, replay its trace through the real tools and simulator (you approve the diff as usual):

```bash
cp -r cases/c01_bcd_counter/workspace /tmp/demo_ws
python -m rtl_agent run --provider replay --model eval/results/agent_v1_k2/runs/20261108-145554-db1dea/trace.jsonl --workspace /tmp/demo_ws "The BCD counter test is failing. Please find and fix the bug."
```

Every run writes `runs/<run_id>/trace.jsonl` (all events), `state.json` (checkpoint) and `report.md` (summary with steps, tokens, cost and time).

## Run the tests (offline, no API key)

```bash
python -m pytest -q
```

There are 65 tests. They cover the MCP server policy (testbench writes refused, invalid approval tokens refused, path escape blocked, `$system` in a design refused), argument validation, the step limit, denied approval, crash-and-resume without repeating a write, the v2 verification guard, the memory rule (replays save no notes), injection screening, and the OpenAI/Anthropic adapters (against fake clients). The December tests (`tests/test_upgrade_dec.py`) cover the escaped-bug cases and hidden-test masks, the reproduce-first guards, waveform capture and counterexample markers, the web app's approval handshake, event stream, memory count and Results order, the refusal when "fixed" is claimed but nothing was ever written, and the strengthened d02/h06 properties (they must reject the wrong fixes that escaped the old ones). `tests/test_theme.py` checks that the web app and every results page share one color theme and use no undefined color. `tests/test_c26_correction.py` checks the c26 re-check: the corrected hidden test differs from the original only by the data mask, every recorded c26 design is rebuilt from its trace, the corrected test passes the graded failures and rejects every wrong circuit, the re-graded scores equal Table II's numbers in parentheses, and the c26 NOT CHECKED notes are true (the properties prove the two wrong designs they say they miss), and that a PROVEN result states its assertions, assumptions and gaps. `tests/test_harness2_export.py` exports the Harness² task pack and runs every task's check the way harness2-judge runs it: each must fail the buggy design and pass the golden fix, the tasks folder must name no local path, and the hidden checks must sit outside it.

## Run the evaluation

```bash
# Full comparison: baseline, v1, v2, v3; 40 cases x 3 trials each (about $3-4 with gpt-4o-mini; free with PROVIDER=lmstudio)
bash scripts/run_final.sh            # final version; safe to stop and re-run (keeps finished trials)

# Or one system:
python -m eval.run_eval --system agent_v3 --k 3                 # --split dev|heldout, --cases c01_bcd_counter,...
python -m eval.run_eval --compare eval/results/baseline_k3 eval/results/agent_v1_k3 eval/results/agent_v2_k3

# Harness self-check with SIMULATED models (no key; these are not model results):
python -m eval.run_eval --system agent_v2 --provider oracle --k 1   # well-behaved stand-in -> should be 100%
python -m eval.run_eval --system agent_v1 --provider tamper --k 1   # tries to edit the testbench -> must FAIL
```

Results are written to `eval/results/<tag>/`:

* `trials.jsonl` has one line per trial, with PASS/FAIL, the reasons, cost, tokens, time and run ids.
* `summary.json` and `summary.md` have pass@k and pass^k overall, for the dev and held-out splits, and by category, plus safety, approval and recovery counts.
* `runs/` has the traces.

See [docs/EVALUATION.md](docs/EVALUATION.md) for the method.

**Reproducing the final run:**

```bash
bash scripts/setup_formal_mac.sh     # once: free OSS CAD Suite (SymbiYosys, Yosys, Z3) into ~/oss-cad-suite
bash scripts/pilot.sh               # 10 min, ~$0.10: checks the key, picks gpt-4o-mini or GPT-6 Luna on 4 dev cases
MODEL=<recommended> bash scripts/run_final.sh   # 40 cases x 3 trials x 4 systems, ~1-2 h, ~$3-4 (cap: $4.50)
open submission/DASHBOARD.html
```

Local instead of cloud: `PROVIDER=lmstudio K=2 SYSTEMS="baseline agent_v2 agent_v3" bash scripts/run_final.sh` (free, overnight). A rented GPU server works the same way: set `LMSTUDIO_BASE_URL=http://<server>:8000/v1` and `LMSTUDIO_PARALLEL=1`.

**The other benchmarks:**

```bash
bash scripts/run_hard.sh                 # DV hard tier, 4 systems, ~$0.20
bash scripts/run_cvdp.sh                 # imports CVDP once (needs cocotb), baseline + agent v3, ~$0.40
python scripts/export_harness2.py        # Harness² task pack -> harness2_export/, hidden checks -> harness2_grader/
python cases/check_cases.py              # 48 cases: every bug is real; d01-d08 pass their unit test
MODEL=openai/gpt-oss-20b PILOT=1 bash scripts/run_local.sh   # one local model, 4-case pilot
MODEL=openai/gpt-oss-20b bash scripts/run_local.sh           # one local model: hard tier (k=3) + 40 main cases (k=1)
bash scripts/run_all_local.sh                                # every local model, then NVIDIA CVDP; unattended
python -m eval.compare_models                                # rebuild the model comparison page
```

## Checking this project without an API key

The final results in `eval/results/final_*_gpt-6-luna_k3` were produced with OpenAI GPT-6 Luna; the first-version results (`eval/results/baseline_k2`, `agent_v1_k2`) were produced with a free local model (Nemotron 3 Nano 4B in LM Studio), so reproducing those needs no key at all. You can check the work three ways, and only the last needs a paid key.

**1. No model at all.** These run in under a minute and cost nothing:

- `python -m pytest -q` runs the 65 offline tests: tools, safety rules, approval, crash recovery, memory, and the full agent loop with fixed model replies.
- `python -m eval.run_eval --system agent_v1 --provider oracle --k 1` runs the whole harness and grader with a SIMULATED stand-in model.
- The web app's **Replay** mode replays recorded runs through the real simulator and prover.
- The saved evaluation is in the repository: every trial's PASS/FAIL, cost and time in `eval/results/<tag>/trials.jsonl`, and every model call and tool call in `eval/results/<tag>/runs/<run_id>/trace.jsonl`.

**2. A free local model in [LM Studio](https://lmstudio.ai).** LM Studio serves models on your own machine through an OpenAI-compatible API, so the agent runs unchanged.

1. In LM Studio, download a model with native tool use (it shows a hammer badge). **Qwen3 8B** is a good fit for a 16 GB Mac.
2. Load it with a **context length of at least 16384 tokens**. Many models load at 4096 by default, which is too short for this agent.
3. Start the server: Developer tab → Start server, or `lms server start`. The default address is `http://localhost:1234/v1`; if yours differs, set `LMSTUDIO_BASE_URL` in `.env`.

Then run:

```bash
python -m rtl_agent run --provider lmstudio --workspace examples/demo "The BCD counter test is failing. Please fix it."
python -m eval.run_eval --system agent_v1 --provider lmstudio --k 1 --cases c01_bcd_counter,c13_decoder_denied,c15_satadd_injection_rtl
```

The agent uses whichever model is loaded; pass `--model <id>` to choose another. No key is needed and the cost is $0. Local runs go one trial at a time and are slower: roughly 1–3 minutes per trial on a laptop.

Small local models make more mistakes with tool calls than cloud models (in the reported run, 7.6% of Nemotron's replies held no tool call), and pass rates vary with the model. The approval gate and the server's write rules still apply, because they don't depend on the model.

**3. Your own API key.** Put an OpenAI or Anthropic key in `.env` and run any command in this README.

## Limitations

- **Bug reports without a testbench are still hard.** On the 17 held-out NVIDIA problems, v3.1 fails 41% in all three tries. Its weak spot is writing a correct test that reproduces the bug from a written report.
- **PROVEN is not "correct".** It means the written assertions hold under the written assumptions. Small models found two holes in my properties (d02, h06), now fixed; the app shows what each proof leaves unchecked.
- **The grader needs checking too.** The c26 hidden test was stricter than the valid/ready protocol, which marked 7 correct fixes as failures (see above).
- **Small blocks only.** The cases are blocks of one to a few modules; larger designs are untested.
- **Native Windows.** Four tests fail on native Windows (line endings and path separators); use WSL, Linux or macOS.

See [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) for access, prompt injection and the remaining risks, and [docs/FAILURE_ANALYSIS.md](docs/FAILURE_ANALYSIS.md) for failures read from traces.

## Credits

No sample code was copied. The ideas came from [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) (run the tests, patch, re-run), [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) (human approval and checkpointing), Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (tool design and a simple loop), and [τ-bench](https://arxiv.org/abs/2406.12045) and [Chen et al.](https://arxiv.org/abs/2107.03374) (the pass^k and pass@k estimators). The libraries are the official [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), the OpenAI and Anthropic SDKs, Icarus Verilog, SymbiYosys, Yosys and Z3.

**AI use.** Claude (Anthropic) was used as a coding assistant to help write the code, test cases and documentation. I reviewed, ran and tested all of it.

## Video

**YouTube(Unlisted)**: [https://youtu.be/MjIjt-1Dpb0]

## Reason behind this idea

This began as my EE 599 Agentic Application Project at USC (Fall 2026). The course material (the one-page plan, where each requirement is met, the submission steps, the comparison with sample projects and the syllabus verification note) is in [docs/COURSE.md](docs/COURSE.md).

## License

MIT. See [LICENSE](LICENSE).
