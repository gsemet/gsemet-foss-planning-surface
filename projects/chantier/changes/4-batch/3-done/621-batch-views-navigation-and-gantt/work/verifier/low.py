# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A very low window: what scrolls, head and base."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, SEL, WT, board, context, open_tab  # noqa: E402

JS = """(s) => { const m = document.querySelector('.main'), d = document.scrollingElement, p = document.querySelector('[role=tabpanel]').getBoundingClientRect(), b = document.querySelector(s).getBoundingClientRect(), v = document.querySelector('.view');
  return { inner: [innerWidth, innerHeight], doc: [d.clientHeight, d.scrollHeight], main: [m.clientHeight, m.scrollHeight, getComputedStyle(m).overflowY, getComputedStyle(m).minHeight], view: Math.round(v.getBoundingClientRect().height),
    panel: [Math.round(p.top), Math.round(p.height)], box: [Math.round(b.top), Math.round(b.bottom)], shell: [...document.querySelectorAll('body > *, body > * > *')].slice(0, 8).map((e) => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().height)) }; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, checkout in (("head", WT), ("base", BASE)):
        with board(checkout) as (url, surface):
            for size in ((1400, 860), (1400, 420), (1400, 300), (812, 375)):
                ctx = context(browser, size)
                page = ctx.new_page()
                open_tab(page, url, "timeline")
                sel = SEL["timeline"] if name == "head" else ".tl"
                print(name, size, page.evaluate(JS, sel))
                ctx.close()
    browser.close()
