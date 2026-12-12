# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A very low window: can the bottom of the view be reached? Head and base."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, SEL, WT, board, context, open_tab  # noqa: E402

CSS = """() => ['html', 'body', '.app', '.side', '.main'].map((s) => { const e = document.querySelector(s), c = getComputedStyle(e);
  return [s, Math.round(e.getBoundingClientRect().height), c.overflowY, c.height, c.minHeight, c.gridTemplateRows]; })"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, checkout in (("head", WT), ("base", BASE)):
        with board(checkout) as (url, surface):
            ctx = context(browser, (1400, 500))
            page = ctx.new_page()
            open_tab(page, url, "timeline")
            sel = SEL["timeline"] if name == "head" else ".tl"
            print(name, "1400x500", page.evaluate(CSS))
            page.mouse.move(1200, 450)
            for _ in range(20):
                page.mouse.wheel(0, 200)
            page.wait_for_timeout(600)
            page.evaluate("document.scrollingElement.scrollTop = 9999; document.querySelector('.app').scrollTop = 9999; document.querySelector('.main').scrollTop = 9999")
            print("  after scrolling everything: box", page.evaluate("(s) => { const r = document.querySelector(s).getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; }", sel),
                  "scrollTops doc/app/main", page.evaluate("[document.scrollingElement.scrollTop, document.querySelector('.app').scrollTop, document.querySelector('.main').scrollTop]"))
            ctx.close()
    browser.close()
