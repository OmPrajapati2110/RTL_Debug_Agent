# Submitting the first version tonight (due Nov 8)

> **Status (Nov 8, evening):** the evaluation is done (Nemotron 3 Nano 4B in LM Studio, k = 2), and the results, failure analysis, improvement plan and both PDFs are in this folder. Only the last step is left:
>
> ```bash
> bash scripts/setup_mac.sh      # recreates .venv (about 2 minutes; the tests should say 26 passed)
> bash scripts/finalize.sh       # creates the GitHub repo, rebuilds the PDFs with its link, commits, tags, pushes
> ```
>
> Then upload `submission/1_Project_Plan.pdf` and `submission/2_Supporting_Materials.pdf` to the LMS, paste the text that `finalize.sh` prints, and add your instructor as a collaborator on GitHub.

## What you're submitting

The first version is required but not graded; you get feedback on it. You submit three things through the LMS:

- **Your GitHub repository's URL and the exact commit hash**, with a Git tag (`v1-first-version`) on that commit. The repo has to contain the working application, setup instructions, the evaluation code, and the saved results.
- **A plan of at most one page** with the title, intended user, task and scope, tools, baseline and evaluation metrics. That's `submission/1_Project_Plan.pdf`.
- **Supporting materials, separately:**
  - at least 10 cases with PASS/FAIL rules (you have 23),
  - initial evaluation results with a baseline comparison,
  - the architecture block diagram,
  - setup and evaluation instructions,
  - an analysis of two failed cases,
  - an improvement plan.

  All of these are in `submission/2_Supporting_Materials.pdf`.

The README also has to contain a "Comparison with sample projects" section and the three-bullet verification note. Both are already written.

Everything is built, except for two things only your own machine and your API key can produce: the real-model results and the analysis of two real failures. The scripts below do almost all of it. Expect about an hour, most of it waiting.

## Step 1: Get an OpenAI API key (about 10 minutes, about $5)

Go to platform.openai.com and sign in or sign up. API billing is separate from ChatGPT Plus, so a ChatGPT subscription doesn't cover it.

Under Settings → Billing, choose "Add credit" and add $5. The whole evaluation should use about $1.

Then, under Settings → API keys, choose "Create new secret key" and copy it right away, because it's shown only once. Never paste it into a chat, a doc, or anything you commit.

## Step 2: Set up the Mac (about 10 minutes)

Unzip the project, open Terminal, `cd` into the `rtl-debug-agent` folder, and run:

```bash
bash scripts/setup_mac.sh
```

The script installs Python 3.12, Icarus Verilog, Git and the GitHub CLI through Homebrew. It creates the `.venv` folder and runs the 26 offline tests, which should all pass.

If it says Homebrew is missing, it prints the one-line install command. Run that, reopen Terminal, and run the script again.

Next, put the key in: run `open -e .env`, replace `sk-your-key-here` with your key, and save.

Optionally, try the agent by hand once so you know what it looks like for your video later:

```bash
.venv/bin/python -m rtl_agent run --workspace examples/demo "The BCD counter test is failing. Please find and fix the bug."
```

It shows a diff and waits for you to type `y`.

## Step 3: Run the evaluation (about 20–40 minutes)

```bash
bash scripts/run_first_version.sh
```

The script does four things:

- checks your key with one tiny call,
- runs the baseline and the first-version agent on all 23 cases, 3 trials each,
- writes `submission/RESULTS.md` and `submission/FAILURE_EXCERPTS.md`,
- builds the two PDFs.

If it stops partway (Wi-Fi drop, rate limit), just run it again. Finished systems are skipped. If you see many rate-limit errors, run it as `WORKERS=1 bash scripts/run_first_version.sh`.

## Step 4: The failure analysis (about 15 minutes)

The brief requires an analysis of two failed cases taken from real traces, so this part can only be written after Step 3.

The fastest way is to attach `submission/RESULTS.md` and `submission/FAILURE_EXCERPTS.md` to your Claude chat. Claude will write `docs/FAILURE_ANALYSIS.md` and adjust the improvement plan to match what actually failed. Paste the result into those files.

Then rebuild the PDFs:

```bash
.venv/bin/python scripts/build_submission.py
```

The script prints "BEFORE YOU SUBMIT" warnings if anything is still missing.

## Step 5: Push, tag and submit (about 5 minutes)

```bash
bash scripts/finalize.sh
```

The first time, it opens a browser so you can log in to GitHub. It then creates a **private** repo called `ee599-rtl-debug-agent`, commits everything, tags `v1-first-version`, pushes, and prints the text to paste into the LMS, including the commit hash.

Because the repo is private, add your instructor as a collaborator on GitHub (repo → Settings → Collaborators). Make the repo public instead only if the course says that's fine.

Finally, upload the two PDFs from `submission/` and paste the printed text into the LMS.

## If something goes wrong and time runs out

Submit on time anyway. Use whatever results you have, and say plainly in the LMS comment what is missing and when you'll add it. The first version is ungraded feedback, so an honest, partial, on-time submission is better than a late one. Never submit the SIMULATED numbers as if they were real results; the PDF builder warns you if you try.

## Using LM Studio instead of an API key (free, local)

Skip Step 1 and leave `.env` as it is. Install LM Studio from lmstudio.ai and open it. Search for and download **Qwen3 8B**; on a Mac with only 8 GB of memory, use **Qwen3 4B** instead.

Load the model and, in its load settings, set **Context Length to 16384** or more. The usual default of 4096 is too short, and the agent will fail. Then go to the Developer tab and switch on **Start server**.

Check that it's working by opening http://localhost:1234/v1/models in your browser; it should list your model. Then run:

```bash
PROVIDER=lmstudio bash scripts/run_first_version.sh
```

Trials run one at a time on your Mac, so the full run takes about 2–4 hours. If time is short, `K=2 PROVIDER=lmstudio bash scripts/run_first_version.sh` halves it; the brief allows any k as long as you report it. Keep the Mac plugged in and awake (System Settings → Battery → prevent sleeping, or run `caffeinate -i` in a second Terminal window).
