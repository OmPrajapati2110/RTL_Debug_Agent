"""The shared color theme: every color variable a page uses is defined, and every results page carries the theme."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "rtl_agent" / "ui" / "static"


def _defined(css: str) -> set[str]:
    return set(re.findall(r"(--[a-z0-9-]+)\s*:", css))


def _used(text: str) -> set[str]:
    return set(re.findall(r"var\((--[a-z0-9-]+)", text))


def test_web_app_uses_only_defined_colors():
    css = (STATIC / "theme.css").read_text(encoding="utf-8") + (STATIC / "styles.css").read_text(encoding="utf-8")
    used = _used(css + (STATIC / "app.js").read_text(encoding="utf-8") + (STATIC / "index.html").read_text(encoding="utf-8"))
    assert used - _defined(css) == set()
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    assert html.index("/static/theme.css") < html.index("/static/styles.css")


def test_results_pages_carry_the_theme_and_define_every_color():
    theme = (STATIC / "theme.css").read_text(encoding="utf-8")
    pages = sorted((ROOT / "submission").glob("DASHBOARD*.html")) + [ROOT / "submission" / "RESULTS_EXPLAINED.html"]
    assert len(pages) >= 6
    for page in pages:
        text = page.read_text(encoding="utf-8")
        assert theme in text, f"{page.name}: rebuild it so it inlines rtl_agent/ui/static/theme.css"
        assert re.search(r'class="[^"]*\bcalm-bg\b', text), f"{page.name}: page background class missing"
        assert _used(text) - _defined(text) == set(), page.name
