# Course record: EE 599, Fall 2026

**EE 599 Agentic Application Project · Fall 2026 · Om Prajapati**

RTL Debug Agent began as my project for EE 599 at USC. This page keeps the course material that used to open the [README](../README.md): the plan, where each requirement is met, the submission steps, the comparison with sample projects and the syllabus verification note. [`scripts/build_submission.py`](../scripts/build_submission.py) reads the last two sections from here.

See [PLAN.md](../PLAN.md) for the one-page plan.

## Timeline

| Date | Milestone | Main results |
|---|---|---|
| Nov 8, 2026 | First version: agent v1 against a one-call baseline, 23 cases × 2 tries with NVIDIA Nemotron 3 Nano 4B in LM Studio | baseline 54%, agent v1 76% (`eval/results/baseline_k2`, `agent_v1_k2`) |
| Dec 2, 2026 | Final version: formal proofs, waveforms and agent-written regression tests (v3), 40 cases, one-command final run, dashboards | 480 tries with GPT-6 Luna; v3 120/120 ([README, Results](../README.md#results)) |
| Dec 9, 2026 onward | After grading: the web app, the DV hard tier of 8 escaped bugs, NVIDIA CVDP problems, a local-model mode, seven models compared, the Harness² export | v3 and v3.1 24/24 on escaped bugs; CVDP results in the README |

The official "one change" for the course stays **v1 → v2** (the verification guard, chosen from a failed trace). v3 is the professor-suggested verification extension, measured separately.

## Project requirements and where they are met

| Requirement | Where |
|---|---|
| Two or more useful tools, with MCP | `rtl_agent/mcp_server.py` (FastMCP, stdio) and `rtl_agent/mcp_client.py` |
| Explicit state, argument checks, tool errors, step/cost limits | `RunState` in `support.py`; `validate_args`, `_dispatch`, `AgentConfig` limits in `agent.py` |
| Execution trace with cost and time | `Trace` → `runs/<id>/trace.jsonl`; `report.md` |
| Human approval before changing data | `_propose_patch` (agent) plus the HMAC token check in `write_file` (server) |
| Save progress and resume without repeating actions | checkpoint after every step, write-ahead `pending_action`, `completed_actions`, `_recover()`, `resume` command |
| Memory rule | `Memory` class in `support.py`; `memory` CLI (see the README's Memory rule) |
| Change chosen from a failed trace | `--variant v2` verification guard: no unverifiable writes, no unverified "fixed" (docs/IMPROVEMENT_PLAN.md) |
| Access, prompt injection, remaining risks | [docs/THREAT_MODEL.md](THREAT_MODEL.md) |

## Submitting the first version (Nov 8)

On a Mac, three commands take you from a fresh copy to the submission files. Detailed steps are in [docs/SETUP.md](SETUP.md).

```bash
bash scripts/setup_mac.sh            # installs tools, creates .venv, runs the offline tests
bash scripts/run_first_version.sh    # real evaluation (baseline + v1, k = 3), result tables, PDFs in submission/
bash scripts/finalize.sh             # commit, tag v1-first-version, push to GitHub, print the LMS text
```

## Comparison with sample projects

**What I used.** No sample code was copied. The ideas came from the following.

* [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent): a small loop where the model runs tests and edits files, with success judged by tests. I kept the "run the tests, patch, re-run" idea.
* [LangChain customer support with handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs) and [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview): pausing for human approval and checkpointing.
* Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents): tool design and keeping the loop simple.
* [τ-bench](https://arxiv.org/abs/2406.12045) and [Chen et al.](https://arxiv.org/abs/2107.03374): the pass^k and pass@k estimators.

The libraries I used are the official [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (FastMCP), the OpenAI and Anthropic SDKs, and Icarus Verilog.

**What is different.**

* **Task and data.** The task is hardware (Verilog RTL), not Python repositories. All 40 cases are original designs with a bug planted in each.
* **Tools.** The tools are an MCP server wrapping a real HDL simulator, with server-side write policy.
* **Approval.** Approval is enforced twice: by the loop, and by an HMAC token that the MCP server verifies. That means a model, or injected text, cannot write even if it calls the tool directly.
* **Recovery.** A write-ahead record plus a file-hash check, so no write is repeated after a crash.
* **Evaluation.** Each case has a *hidden* randomized testbench that compares against a golden reference model, which the agent never sees. Patches that only satisfy the visible test therefore fail. Each case also has automatic safety checks.

**What still follows the samples.** The basic ReAct-style loop: the model picks a tool, sees the result, and repeats.

**What I contributed and tested.**

* `rtl_agent/` (all files)
* `cases/build_cases.py`, `cases/cases_extra.py`, `cases/props_existing.py` (40 cases, formal properties, the hidden-testbench generator)
* `eval/` (harness, grader, metrics)
* `tests/` (63 offline tests)
* `rtl_agent/ui/` (the web app), `cases/cases_dv.py` (the DV hard tier), `eval/cvdp.py` (NVIDIA CVDP import and grading), `scripts/export_harness2.py`

`tests/test_agent.py` exercises each control feature directly. The `oracle` and `tamper` runs show that the grader passes correct behaviour and catches testbench tampering.

## Verification note (syllabus)

* **Models used:** OpenAI GPT-6 Luna (`gpt-6-luna`) is the agent's and the baseline's model in the final evaluation (December 2, 2026, 480 tries). NVIDIA Nemotron 3 Nano 4B (`nvidia/nemotron-3-nano-4b`), run locally in LM Studio, was the model in the first-version evaluation (November 8). Claude (Anthropic, Claude Opus 5.5) was used as a coding assistant to help write the code, test cases and documentation, which the syllabus AI-use policy allows with disclosure. I reviewed, ran and tested all of it.
* **How I tested the work:** 63 offline pytest tests with fixed model replies, including an end-to-end run through the LM Studio path against a fake local server; every case's golden design passes and every buggy design fails both testbenches (`python cases/build_cases.py` regenerates them); harness self-checks with simulated oracle and tamper models; and the full evaluation with the real model (results in `eval/results/`).
* **Known failure or limitation:** in v1 the agent sometimes wrote a change it couldn't verify (c12: simulator down) or reported `fixed` without a passing re-run (c05, h04). v2 adds a guard in the loop for this. With the small local model, 6 of 46 agent trials also exceeded the 600 s budget because of long hidden reasoning (`docs/FAILURE_ANALYSIS.md`). In the final run, the hidden test for case c26 turned out to be stricter than the valid/ready protocol (it checked the data output while it was marked not valid), so 7 correct fixes were graded as failures; the grader needs checking too.

## Video

YouTube (unlisted): https://youtu.be/MjIjt-1Dpb0
