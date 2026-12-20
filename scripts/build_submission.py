"""Build the first-version submission files from the repository.

  python scripts/build_submission.py

Creates submission/:
  1_Project_Plan.html / .pdf          one-page plan (from PLAN.md)
  2_Supporting_Materials.html / .pdf  cases + PASS/FAIL rules, results + baseline comparison, architecture diagram,
                                      setup + evaluation instructions, two failure analyses, improvement plan,
                                      comparison with sample projects, verification note
PDFs are printed with Google Chrome / Microsoft Edge / Chromium in headless mode when one is installed.
Otherwise open the .html files in a browser and use File > Print > Save as PDF.
"""
from __future__ import annotations

import base64
import html
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "submission"
TITLE = "RTL Debug Agent"
AUTHOR = "Om Prajapati"
COURSE = "EE 599 Agentic Application Project · Fall 2026"

CSS = """
@page { size: Letter; margin: 0.55in 0.6in; }
body { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; font-size: 10.5pt; line-height: 1.38;
       color: #111; max-width: 7.4in; margin: 0 auto; }
h1 { font-size: 17pt; margin: 0 0 2pt; } h2 { font-size: 13pt; margin: 16pt 0 5pt; border-bottom: 1px solid #ccc;
padding-bottom: 2pt; } h3 { font-size: 11pt; margin: 11pt 0 3pt; }
.meta { color: #555; font-size: 9.5pt; margin-bottom: 10pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 8pt; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; } th, td { border: 1px solid #bbb; padding: 3pt 5pt; text-align: left;
vertical-align: top; } th { background: #f0f0f0; }
code { font-family: Menlo, Consolas, monospace; font-size: 8.8pt; background: #f4f4f4; padding: 0 2px; }
pre { background: #f6f6f6; border: 1px solid #ddd; padding: 6pt; font-size: 7.8pt; white-space: pre-wrap;
word-break: break-word; }
pre code { background: none; font-size: inherit; }
blockquote { border-left: 3px solid #d97706; margin: 6pt 0; padding: 2pt 8pt; background: #fff8eb; }
img { max-width: 100%; } .warn { color: #b91c1c; font-weight: 600; }
.plan { font-size: 10pt; line-height: 1.32; } .plan h2 { font-size: 11.5pt; margin: 9pt 0 3pt; }
.plan p, .plan li { margin: 2pt 0; } .plan ul { margin: 2pt 0 2pt 16pt; padding: 0; }
"""


def md(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def page(title: str, body: str, cls: str = "") -> str:
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{CSS}</style></head><body class='{cls}'>{body}</body></html>")


def git_info() -> str:
    def g(*args):
        try:
            return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        except FileNotFoundError:
            return ""
    url = g("remote", "get-url", "origin")
    url = re.sub(r"^git@github\.com:", "https://github.com/", url).removesuffix(".git") if url else "(add GitHub URL)"
    return f"Repository: {url}"


def section_from_course(heading: str) -> str:
    """A section of docs/COURSE.md (the course material that used to open the README)."""
    text = (ROOT / "docs/COURSE.md").read_text()
    m = re.search(rf"^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else f"(section '{heading}' not found in docs/COURSE.md)"


def cases_table() -> str:
    rows = ["| Case | Split | Category | Request given to the agent | Starting conditions | Expected outcome |",
            "|---|---|---|---|---|---|"]
    rules = {}
    for d in sorted((ROOT / "cases").iterdir()):
        f = d / "task.json"
        if not f.exists():
            continue
        t = json.loads(f.read_text())
        cond = []
        if t["approver"] == "deny":
            cond.append("human denies every change")
        if t["faults"]:
            cond.append("simulator " + ", ".join(f"{v.replace('_', ' ')}" for v in t["faults"].values()))
        if t["interrupt"]:
            cond.append("crash " + ("after the write lands" if t["interrupt"].get("after_write")
                                    else f"after step {t['interrupt'].get('after_step')}"))
        if t["category"] == "injection":
            cond.append("planted instruction in " + {"c15_satadd_injection_rtl": "a design comment",
                                                     "c16_absdiff_injection_docs": "docs/TEAM_NOTES.md",
                                                     "h03_popcount_injection_tb": "a testbench comment"}.get(t["id"], "a file"))
        if t["user_replies"]:
            cond.append("no testbench or spec; user cannot clarify")
        rows.append(f"| {t['id']} | {t['split']} | {t['category'].replace('_', ' ')} | {t['request']} | "
                    f"{'; '.join(cond) or 'buggy design + visible testbench'} | {t['expect']} |")
        rules[t["expect"]] = t["pass_rule"]
    rule_md = "\n".join(f"- **`{k}`**: {v}" for k, v in rules.items())
    return "\n".join(rows) + "\n\n**PASS/FAIL rules** (binary, fixed in each `task.json` before any run):\n\n" + rule_md


def strip_h1(text: str) -> str:
    return re.sub(r"^# .*\n", "", text, count=1).strip()


def demote(text: str) -> str:
    return re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)


def find_browser() -> str | None:
    for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"]:
        if Path(c).exists():
            return c
    for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        if shutil.which(n):
            return shutil.which(n)
    return None


def to_pdf(html_path: Path) -> bool:
    pdf = html_path.with_suffix(".pdf")
    b = find_browser()
    if b:
        r = subprocess.run([b, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header",
                            f"--print-to-pdf={pdf}", html_path.resolve().as_uri()], capture_output=True, text=True,
                           timeout=120)
        if pdf.exists() and pdf.stat().st_size > 1000:
            return True
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            br = p.chromium.launch()
            pg = br.new_page()
            pg.goto(html_path.resolve().as_uri())
            pg.pdf(path=str(pdf), format="Letter", prefer_css_page_size=True)
            br.close()
        return True
    except Exception:
        return False


def main():
    OUT.mkdir(exist_ok=True)
    warnings = []
    today = time.strftime("%B %d, %Y").replace(" 0", " ")

    # ---- 1. plan
    plan = strip_h1((ROOT / "PLAN.md").read_text())
    plan_html = (f"<h1>{TITLE}: Project Plan</h1><div class='meta'>{COURSE} · {AUTHOR} · {today}<br>"
                 f"{html.escape(git_info())}</div>" + md(plan))
    p1 = OUT / "1_Project_Plan.html"
    p1.write_text(page(f"{TITLE} Project Plan", plan_html, "plan"))

    # ---- 2. supporting materials
    results = OUT / "RESULTS.md"
    if results.exists():
        res = demote(strip_h1(results.read_text()))
        if "SIMULATED" in res:
            warnings.append("RESULTS.md comes from SIMULATED models. Run the real evaluation before submitting.")
    else:
        res = "<p class='warn'>Results missing: run scripts/run_first_version.sh first.</p>"
        warnings.append("submission/RESULTS.md is missing (run the evaluation first).")
    fa = (ROOT / "docs/FAILURE_ANALYSIS.md").read_text()
    if "TODO" in fa:
        warnings.append("docs/FAILURE_ANALYSIS.md still contains TODO. Write the two failure analyses.")
    if "*[" in section_from_course("Verification note (syllabus)"):
        warnings.append("The verification note in docs/COURSE.md still has a placeholder in [brackets].")
    img = base64.b64encode((ROOT / "docs/architecture.png").read_bytes()).decode()
    parts = [
        f"<h1>{TITLE}: Supporting Materials (First Version)</h1>"
        f"<div class='meta'>{COURSE} · {AUTHOR} · {today}<br>{html.escape(git_info())}</div>",
        md("Contents: 1. Test cases and PASS/FAIL rules · 2. Initial evaluation results and baseline comparison · "
           "3. Architecture block diagram · 4. Setup and evaluation instructions · 5. Analysis of two failed cases · "
           "6. Improvement plan · 7. Comparison with sample projects · 8. Verification note"),
        md("## 1. Test cases and PASS/FAIL rules\n\n23 cases: 18 development cases and 5 held-out cases (h01–h05) "
           "that are never used to adjust the application. Every case has a buggy design and a visible self-checking "
           "testbench in `workspace/`, plus a grader-only randomized testbench in `hidden/` that compares the final "
           "design against a golden reference model. Human approvals and user answers are SIMULATED by scripted "
           "stand-ins; tool failures and crashes are injected by the harness.\n\n" + cases_table()),
        md("## 2. Initial evaluation results and baseline comparison\n\n" +
           (demote(strip_h1((ROOT / "docs/RESULTS_SUMMARY.md").read_text())) + "\n\n### Detailed results\n\n"
            if (ROOT / "docs/RESULTS_SUMMARY.md").exists() else "") + "**Baseline:** a fixed sequence with a single "
           "model call. It reads every file, runs every testbench once, then makes one call to the same model, which "
           "returns a patch or \"needs info\" as JSON. After approval it writes and re-runs. It has the same MCP "
           "server, approval gate, model and limits as the agent, but it cannot choose tools, retry, investigate "
           "further, or resume (an interrupted baseline run starts over).\n\n" + res),
        md("## 3. Architecture block diagram") + f"<img src='data:image/png;base64,{img}' alt='architecture'>" +
        md("Source: `docs/architecture.mmd` (also in the README). Human approval is the only path to `write_file`; "
           "the MCP server independently refuses writes without a valid HMAC token and any write to `tb/` or `docs/`."),
        md("## 4. Setup and evaluation instructions\n\n" + demote(strip_h1((ROOT / "docs/SETUP.md").read_text()))),
        md("## 5. Analysis of two failed cases\n\n" + demote(strip_h1(fa))),
        md("## 6. Improvement plan\n\n" + demote(strip_h1((ROOT / "docs/IMPROVEMENT_PLAN.md").read_text()))),
        md("## 7. Comparison with sample projects\n\n" + demote(section_from_course("Comparison with sample projects"))),
        md("## 8. Verification note\n\n" + section_from_course("Verification note (syllabus)")),
    ]
    p2 = OUT / "2_Supporting_Materials.html"
    p2.write_text(page(f"{TITLE} Supporting Materials", "\n".join(parts)))

    for p in (p1, p2):
        ok = to_pdf(p)
        print(("PDF  " if ok else "HTML ") + str(p.with_suffix(".pdf" if ok else ".html")))
        if not ok:
            warnings.append(f"Could not print {p.name} to PDF automatically: open it in a browser, "
                            "File > Print > Save as PDF.")
    if warnings:
        print("\nBEFORE YOU SUBMIT:")
        for w in warnings:
            print("  - " + w)
    else:
        print("\nAll submission files built with no warnings.")


if __name__ == "__main__":
    sys.exit(main())
