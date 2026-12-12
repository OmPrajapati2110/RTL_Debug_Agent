"""The calm color theme shared by the web app and every results page.

One source of truth: rtl_agent/ui/static/theme.css. The page generators inline it, so each page still works as a
single file opened from disk, with no server.
"""
from __future__ import annotations

from pathlib import Path

THEME_FILE = Path(__file__).resolve().parent.parent / "rtl_agent" / "ui" / "static" / "theme.css"
THEME_CSS = THEME_FILE.read_text(encoding="utf-8")
