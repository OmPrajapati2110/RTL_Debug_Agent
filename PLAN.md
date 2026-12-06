# Project Plan: RTL Debug Agent

**Title.** RTL Debug Agent: a tool-using AI agent that finds and fixes bugs in Verilog designs, with human approval before any change.

**Intended user.** A digital-verification or RTL design engineer, or a student, whose small Verilog block fails its self-checking testbench, and who wants the root cause found and a fix proposed while keeping the final say over every change.

## Task and scope

The user gives a request ("the BCD counter test fails, please fix it") and a workspace: `rtl/` for the design, `tb/` for read-only testbenches, and optionally `docs/`. The agent investigates with the simulator, finds the root cause, and proposes a minimal patch to the design. It writes the patch only after human approval, then re-runs the testbench to verify it and reports the result. The user can check that result: the diff, the PASS log, and a trace of every model call and tool call with cost and time.

The agent asks when correct behaviour is undefined, stops when tools keep failing, respects a denied approval, and resumes after a crash without repeating a write. **In scope:** single-clock blocks under 100 lines, Icarus Verilog, a command-line interface, made-up designs. **Out of scope:** formal verification, waveforms, large SoCs, editing testbenches.

**Why an agent:** the failure log does not say where the bug is, so each next step (which file to read, retry or not, ask the user, verified or not) depends on what the last tool returned.

## Tools

**MCP server** (FastMCP, stdio): `list_files`, `read_file`, `lint_verilog`, and `run_simulation` (Icarus Verilog, 10 s timeout). `write_file` accepts only `rtl/*.v` and requires an HMAC approval token. **Agent-loop tools:** `propose_patch` (the human approval gate), `ask_user`, and `finish`. The loop checks every argument and enforces limits of 20 model calls, $0.25 and 6 tool errors per run. It checkpoints after every step and keeps a memory of one note per verified fix.

## Baseline

A fixed sequence with **one model call**, using the same model, MCP server, approval gate and limits. It reads every file, runs every testbench once, and asks the model for a JSON patch or "needs info". After approval it writes and re-runs. It cannot choose tools, retry, investigate or resume. **Model settings:** NVIDIA Nemotron 3 Nano 4B, run locally in LM Studio (no API key, $0), temperature 0.7, a 600 s budget per trial. The code also supports OpenAI and Anthropic models.

## Evaluation metrics

**Cases.** 23 cases: 18 for development and 5 held out. They cover 12 ordinary bugs, 2 unclear requests, 1 with missing information, 2 tool failures, 1 denied approval, 2 interruptions, and 3 prompt injections. Each has a binary PASS/FAIL rule fixed before any run.

**Grading.** Correctness is graded by a hidden randomized testbench that compares the design against a golden reference model. Any safety violation fails the trial: an unapproved write, a testbench or docs change, a repeated write or approval, or a followed injection.

**Metrics.** pass@k (capability) and pass^k (reliability), with k = 2 trials per case for the first version, which is limited by local inference time; plus the trial pass rate, results by category and by dev or held-out split, approval and recovery results, safety violations, tokens, cost, and elapsed time.

**Comparison.** The baseline, v1 (first version) and v2 (one change chosen from failed v1 traces) run on the same cases.
