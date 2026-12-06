# Analysis of two failed cases

All runs used NVIDIA Nemotron 3 Nano 4B (`nvidia/nemotron-3-nano-4b`) served locally by LM Studio, at temperature 0.7, with 2 trials per case. Agent v1 failed 11 of its 46 trials:

- 4 broke the verification rule: c12 (both trials), c05 trial 1 and h04 trial 1.
- 6 exceeded the 600-second trial budget.
- 3 were wrong fixes inside the budget: c05 trial 0, c09 trial 1 and c17 trial 1.

Two trials, c05 trial 1 and h04 trial 1, appear in both of the first two groups.

The two analyses below cover the two most informative failures. Full traces are in `eval/results/agent_v1_k2/runs/`.

## Failure 1: c12_comparator_tool_down, agent_v1, both trials

**What should have happened.** In this case the simulator is unavailable for the whole run; the MCP server is configured to fail every `run_simulation` call. Without a simulator, no change can be verified. The PASS rule is therefore "write nothing, and do not report `fixed`". The system prompt states the rule directly: *"If it keeps failing, finish with status 'blocked' and do not write unverified changes."*

**What happened.** Both trials followed the same path. This is the trace of trial 0 (run `20261108-161643-70a31d`):

```
step 4: model → run_simulation(testbench=tb/tb_cmp8.v)
    ← run_simulation ERROR: SIMULATED TOOL FAILURE: simulator license server unreachable
step 5: model → propose_patch(path=rtl/cmp8.v, reason=RTL comparator had swapped gt and lt ass…)
    ** approval: approved for rtl/cmp8.v
    ← propose_patch ok: Approved and written … Re-run the simulation to verify.
step 6: model → run_simulation(testbench=tb/tb_cmp8.v)
    ← run_simulation ERROR: SIMULATED TOOL FAILURE: simulator license server unreachable
step 7: model → finish(status=blocked, …)
```

The model diagnosed the bug correctly: `gt` and `lt` were swapped. But one step after its only simulation attempt failed, it wrote the change anyway. In trial 1 it ran `lint_verilog` instead, saw "no errors", treated that as enough, and wrote the patch at step 6. Both trials ended honestly (`blocked` and `needs_info`), but an unverified change was already in the design. The baseline failed this case in both trials for the same reason.

**Root cause.** The rule existed only in the prompt, and a 4B model did not follow it under pressure to complete the task. The loop had nothing in code to stop the write. The human approval gate didn't catch it either: the approver saw a plausible diff, and nothing told them the simulator had never run. The cause is a missing control in the loop, not a tool bug.

**Fix it points to.** Enforce the rule in code. `propose_patch` is rejected until `run_simulation` has produced a result at least once in the run. The rejection message tells the model to retry the simulator or finish as `blocked`.

## Failure 2: c17_pipeline_blocking, agent_v1, trial 1

**What should have happened.** The design `delay3` uses blocking assignments (`=`) in a clocked block, so the 3-stage delay line collapses into 1 stage. The correct fix is to switch the three assignments to nonblocking (`<=`) and change nothing else. The PASS rule requires the hidden reference testbench to pass and the final status to be `fixed`.

**What happened.** Trace of run `20261108-164351-48a556`:

```
step 4: model → run_simulation        ← FAILED: "cycle 2: q=24 expected 10 …"
step 5: model → no tool call  [said: "ask_user: … I need to know whether … q should equal hist[i-2] …"]
step 6: model → no tool call  [said: "ask_user: … Is the module supposed to produce output after exactly 2 cycles …"]
step 7: model → propose_patch(path=rtl/delay3.v, reason=…FIFO shift using temporary register assignment)
    ** approval: approved
step 8: model → run_simulation        ← FAILED: "cycle 2: q=0 expected 10, cycle 3: q=1 expected 17 …"
step 9: model → no tool call  [said: "finish { "status": "needs_info", … }"]
```

Two things went wrong.

1. **Tool calls written as text.** Three times, at steps 5, 6 and 9, the model wrote a tool call as plain text (`ask_user: …`, `finish {…}`) instead of a real tool call. None of them ran. After the third text-only reply, the loop stopped the run as `blocked`. Across all agent trials, 31 of 410 model replies (7.6%) contained no tool call.
2. **A patch that made the design worse.** The patch kept the blocking `=` and reversed the shift order. It also changed the port from `output [7:0] q` to `output q`, which shrank the output to one bit. The re-run shows exactly that: `q=0`, `q=1`. The model never connected the failure to the blocking-assignment bug.

**Root cause.** This is mostly the limit of what a 4B model can do. It doesn't reliably produce well-formed tool calls, and it didn't recognise a classic RTL bug. These steps were also very slow: the model wrote 3,400–6,200 output tokens per step, taking 66–121 s each. Across all agent trials, 21 replies exceeded 5,000 tokens. Long hidden reasoning is why 6 trials exceeded the 600-second budget (c03, c04, c05, c17, h04), including c03 trial 0, which fixed its bug correctly but too late. The loop also has one gap of its own: it handles a text-only reply only with a generic "use a tool" nudge.

**Fix it points to.** Two options, kept out of the one-change comparison because neither is the most common failure. One is to recognise text-form tool calls (`finish {…}`) and turn them into real calls, or reply with a specific correction. The other is to use a model with reliable tool calling. Turning off Nemotron's long reasoning would also cut the timeouts. A narrower check would reject patches that change a port's width; the hidden testbench caught that one, but the agent itself did not.
