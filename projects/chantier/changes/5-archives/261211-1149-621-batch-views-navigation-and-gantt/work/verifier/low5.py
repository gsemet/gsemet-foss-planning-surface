# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The three views at head on short windows: what is inside the window, and what the main area can
scroll."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import SEL, board, context, open_tab  # noqa: E402

JS = """(s) => { const m = document.querySelector('.main'), r = document.querySelector(s).getBoundingClientRect();
  return { main: [m.clientHeight, m.scrollHeight], box: [Math.round(r.top), Math.round(r.bottom)], window: innerHeight, boxPixelsInWindow: Math.max(0, Math.round(Math.min(r.bottom, innerHeight) - r.top)), belowWindow: Math.max(0, Math.round(r.bottom - innerHeight)) }; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, surface):
        for size in ((1280, 600), (844, 390), (812, 375)):
            for tab in ("timeline", "gantt", "kanban"):
                ctx = context(browser, size)
                page = ctx.new_page()
                open_tab(page, url, tab)
                print(f"{size[0]}x{size[1]} {tab}", page.evaluate(JS, SEL[tab]))
                ctx.close()
    browser.close()
