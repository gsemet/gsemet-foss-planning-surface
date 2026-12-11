# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""An open PR panel with nothing but a short content, and the finger swipe of pan.py from its own
background point."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PHONE, SEL, board, context, open_tab  # noqa: E402
from pan import BG, OWN, swipe  # noqa: E402
from shell2 import PANEL  # noqa: E402

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, _):
        for size in ((812, 375), (1000, 500), (1000, 800)):
            ctx = context(browser, size)
            page = ctx.new_page()
            open_tab(page, url, "timeline")
            page.click(".prtoggle")
            page.wait_for_timeout(300)
            page.evaluate("[...document.querySelectorAll('.prbody .card')].forEach((c) => c.remove())")
            page.wait_for_timeout(200)
            print(f"{size[0]}x{size[1]} no card", page.evaluate(PANEL))
            ctx.close()
        for fx in (0.5, 0.3):
            ctx = context(browser, PHONE)
            page = ctx.new_page()
            open_tab(page, url, "kanban")
            point = page.evaluate(BG, [SEL["kanban"], OWN, fx])
            under = page.evaluate("([x, y]) => { const e = document.elementFromPoint(x, y); return e.tagName + '.' + e.className; }", point)
            cdp = ctx.new_cdp_session(page)
            print("point", point, under, swipe(page, cdp, SEL["kanban"], 0, point, -150))
            ctx.close()
    browser.close()
