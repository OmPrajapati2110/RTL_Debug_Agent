"""What a formal proof covers, read from its properties file, to show beside every proof result.

PROVEN means the file's assert statements hold for every input sequence its assume statements allow. It says nothing
about behaviour no assertion states. This module lists the assertions, the assumptions and the file's own
"NOT CHECKED:" notes, so a result is never read as "the design is correct".
"""
from __future__ import annotations

import re
from pathlib import Path

_STMT = re.compile(r"\b(assert|assume)\s*\(")
_IF = re.compile(r"\bif\s*\(")
_RESET = re.compile(r"initial\s+assume\s*\(\s*!?\s*(rst|reset|rst_n|reset_n)\s*\)\s*;")


def _close(s: str, i: int) -> int:
    """s[i] is '(' : the index just after its matching ')'."""
    depth = 0
    for j in range(i, len(s)):
        depth += {"(": 1, ")": -1}.get(s[j], 0)
        if depth == 0:
            return j + 1
    return len(s)


def _guard(code: str, upto: int) -> str:
    """The condition of the last `if (...)` before position upto on this line, if any."""
    found = ""
    for m in _IF.finditer(code, 0, upto):
        end = _close(code, m.end() - 1)
        if end <= upto:
            found = code[m.end():end - 1].strip()
    return found


def method(sequential: bool, depth: int | None = None) -> str:
    if sequential:
        return (f"k-induction, depth {depth or 20}: the assertions hold at every clock cycle with no time limit, "
                "for every input sequence the assumptions allow")
    return "every combination of input values (combinational logic, so no time is involved)"


def describe(props: Path) -> dict:
    text = props.read_text(errors="replace")
    sequential = "posedge" in text
    res = {"file": props.name, "sequential": sequential, "method": method(sequential),
           "assertions": [], "assumptions": [], "not_checked": []}
    above = ""    # the last full-line comment: it often explains an assumption written a few lines below it
    blocks = []   # the if-conditions of the begin ... end blocks we are inside
    note = False  # the previous line was a NOT CHECKED note
    for line in text.splitlines():
        code, _, comment = line.partition("//")
        code, comment = code.strip(), comment.strip()
        if not code:
            raw = line.strip()[2:]
            if comment.upper().startswith("NOT CHECKED:"):
                res["not_checked"].append(comment.split(":", 1)[1].strip())
                note = True
                continue
            if note and raw.startswith("  ") and comment:   # an indented comment line continues the note
                res["not_checked"][-1] += " " + comment
                continue
            note = False
            if comment:
                above = comment
            continue
        note = False
        if re.search(r"\bbegin\s*$", code):
            blocks.append(_guard(code, len(code)))
        for m in _STMT.finditer(code):
            kind = m.group(1)
            end = _close(code, m.end() - 1)
            when = " && ".join(c for c in [*blocks, _guard(code, m.start())] if c)
            # f_past_valid only skips the first cycle, where past values do not exist yet
            when = re.sub(r"^f_past_valid( && )?", "", when)
            item = {"expr": code[m.end():end - 1].strip(), "when": when, "text": comment}
            if kind == "assert":
                res["assertions"].append(item)
            else:
                if not item["text"] and _RESET.fullmatch(code):
                    item["text"] = "the design starts in reset (reset may come again at any later cycle)"
                item["text"] = item["text"] or above.removeprefix("environment:").strip()
                res["assumptions"].append(item)
        for _ in re.findall(r"\bend\b", code):
            if blocks:
                blocks.pop()
    return res


def summary(scope: list[dict]) -> str:
    """One line for a tool result: what a PROVEN result covers."""
    a = sum(len(s["assertions"]) for s in scope)
    u = sum(len(s["assumptions"]) for s in scope)
    return f"{a} assertion{'s' * (a != 1)} proven under {u} assumption{'s' * (u != 1)}"
