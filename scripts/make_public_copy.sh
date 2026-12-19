#!/usr/bin/env bash
# Make a clean public copy of this project for a portfolio repository (your own GitHub account).
#
#   bash scripts/make_public_copy.sh                 # -> ../rtl-debug-agent-public
#   OUT=~/code/rtl-debug-agent bash scripts/make_public_copy.sh
#
# Left out: secrets (.env), local environments, scratch runs, course to-do files and course PDFs, the NVIDIA CVDP data
# (third-party licenses: users download it with python -m eval.cvdp import), and generated exports. CVDP results keep
# their scores (trials.jsonl, summaries) but not the run traces, which contain NVIDIA's RTL and bug reports, and the
# dashboards keep the CVDP scores but not the bug-report text.
# Nothing is pushed: the script prints the commands to create the repository and push it yourself.
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="${OUT:-../rtl-debug-agent-public}"
if [ -e "$OUT" ]; then echo "$OUT already exists; remove it or set OUT=..."; exit 1; fi
mkdir -p "$OUT"
rsync -a \
  --exclude .git --exclude .venv --exclude venv --exclude .env --exclude '.DS_Store' --exclude __pycache__ \
  --exclude .pytest_cache --exclude '/runs' --exclude demo_runs --exclude ui_runs --exclude cases_cvdp \
  --exclude harness2_export --exclude harness2_grader --exclude eval/results.zip --exclude memory/memory.json --exclude .github \
  --exclude SUBMIT_TONIGHT.md --exclude TONIGHT.md \
  --exclude 'submission/1_Project_Plan.*' --exclude 'submission/2_Supporting_Materials.*' \
  --exclude 'submission/VIDEO_SCRIPT*.md' --exclude 'submission/LINKEDIN*.md' --exclude 'submission/RECORDING*.md' \
  --exclude 'eval/results/*cvdp*/runs' \
  ./ "$OUT/"
# CVDP bug reports are NVIDIA's text; then make sure no CVDP prompt or RTL line is left anywhere in the copy
python3 - "$OUT" <<'EOF'
import json, pathlib, sys
out = pathlib.Path(sys.argv[1])
for f in (out / "submission").glob("DASHBOARD*.html"):
    s = f.read_text()
    a = s.find("const D=")
    if a < 0:
        continue
    a += len("const D=")
    b = s.index(";const S=D.systems", a)
    d = json.loads(s[a:b])
    for cid, c in d.get("cases", {}).items():
        if cid.startswith("cvdp_"):
            c["request"] = "NVIDIA CVDP problem (bug report not included here; python -m eval.cvdp import downloads it)"
    f.write_text(s[:a] + json.dumps(d).replace("</", "<\\/") + s[b:])
probes = set()
for task in pathlib.Path("cases_cvdp").glob("*/task.json"):
    prompt = json.loads(task.read_text())["request"].split("\n\n", 1)[-1]
    rtl = [p.read_text(errors="ignore") for p in (task.parent / "workspace" / "rtl").rglob("*") if p.is_file()]
    for text in [prompt] + rtl:
        lines = [l.strip() for l in text.splitlines() if sum(ch.isalnum() for ch in l) >= 16]
        probes.update(sorted(lines, key=len)[-2:])
leaks = sorted({str(p.relative_to(out)) for p in out.rglob("*") if p.is_file() and p.suffix in
                (".py", ".md", ".html", ".json", ".jsonl", ".v", ".sv", ".txt", ".js", ".log")
                for t in [p.read_text(errors="ignore")] if any(x in t for x in probes)})
if leaks:
    sys.exit("CVDP text found in the copy:\n  " + "\n  ".join(leaks[:20]))
print(f"no CVDP text in the copy ({len(probes)} probes)" if probes else "cases_cvdp/ not found: CVDP leak check skipped")
EOF
# the guides name the private course repository; point them at the public one instead
COURSE_URL="https://github.com/usc-agentic/ee599-designing-and-building-autonomous-ee599-agentic-applic-omprajapati2110"
PUBLIC_URL="${PUBLIC_URL:-https://github.com/OmPrajapati2110/RTL_Debug_Agent}"
grep -rl --include='*.md' "$COURSE_URL" "$OUT" | while read -r f; do sed -i.bak "s#$COURSE_URL#$PUBLIC_URL#g" "$f" && rm -f "$f.bak"; done
# on GitHub Pages a link to a Markdown file or a folder does not open: send those two to the repository page
sed -i.bak -e "s#href=\"../START_HERE.md\"#href=\"$PUBLIC_URL/blob/main/START_HERE.md\"#" \
  -e "s#href=\"../docs/C26_CHECKER_CORRECTION.md\"#href=\"$PUBLIC_URL/blob/main/docs/C26_CHECKER_CORRECTION.md\"#" \
  -e "s#href=\"../eval/results/\"#href=\"$PUBLIC_URL/tree/main/eval/results\"#" "$OUT/submission/RESULTS_EXPLAINED.html"
rm -f "$OUT/submission/RESULTS_EXPLAINED.html.bak"
# the GitHub Pages front page opens the plain-words results page
cat > "$OUT/index.html" <<'HTML'
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>RTL Debug Agent</title>
<meta http-equiv="refresh" content="0; url=submission/RESULTS_EXPLAINED.html"></head>
<body><p><a href="submission/RESULTS_EXPLAINED.html">RTL Debug Agent: the results, in plain words</a></p></body></html>
HTML
# GitHub Pages serves the dashboards as web pages; .nojekyll serves every file as it is
touch "$OUT/.nojekyll"
if [ ! -f "$OUT/LICENSE" ]; then
  cat > "$OUT/LICENSE" <<EOF
MIT License

Copyright (c) $(date +%Y) Om Prajapati

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
EOF
fi
# a last check that no key slipped in
if grep -rIl --exclude-dir=.venv -E "sk-(proj-)?[A-Za-z0-9_-]{20,}" "$OUT" >/dev/null; then
  echo "WARNING: something that looks like an API key is in the copy:"; grep -rIl -E "sk-(proj-)?[A-Za-z0-9_-]{20,}" "$OUT"; exit 1
fi
echo "Public copy in $OUT ($(du -sh "$OUT" | cut -f1)). To publish it from your account:"
echo "  cd $OUT && git init -b main && git add -A && git commit -m 'RTL Debug Agent'"
echo "  gh repo create rtl-debug-agent --public --source . --push      # or create it on github.com and push"
echo "To update the existing public repository instead, copy this folder over a clone of it (keep its .git and"
echo ".github folders), then commit and push."
