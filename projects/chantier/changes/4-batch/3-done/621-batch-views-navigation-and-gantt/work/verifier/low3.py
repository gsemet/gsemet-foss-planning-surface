# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Short windows: after scrolling everything a user can scroll (the main area and the view's box,
each to its end), how much of the Timeline and of its last lane is inside the window? Head and base."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, SEL, WT, board, context, open_tab  # noqa: E402

JS = """(s) => { const m = document.querySelector('.main'), box = document.querySelector(s);
  m.scrollTop = m.scrollHeight; box.scrollTop = box.scrollHeight;
  const b = box.getBoundingClientRect(), heads = [...document.querySelectorAll('.lhead')], last = heads[heads.length - 1].getBoundingClientRect(), side = document.querySelector('.side').getBoundingClientRect();
  return { window: innerHeight, sidebar: Math.round(side.height), main: [m.clientHeight, m.scrollHeight, m.scrollTop], box: [Math.round(b.top), Math.round(b.bottom)], lanes: heads.length,
    lastLane: [Math.round(last.top), Math.round(last.bottom)], lastLaneInWindow: last.bottom <= innerHeight, boxPixelsInWindow: Math.max(0, Math.round(Math.min(b.bottom, innerHeight) - Math.max(b.top, 0))) }; }"""

shots = Path(__file__).parent / "evidence"
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, checkout in (("before", BASE), ("after", WT)):
        with board(checkout) as (url, surface):
            for size in ((1400, 700), (1366, 625), (1280, 560), (812, 375), (667, 375)):
                ctx = context(browser, size)
                page = ctx.new_page()
                open_tab(page, url, "timeline")
                sel = SEL["timeline"] if name == "after" else ".tl"
                print(name, f"{size[0]}x{size[1]}", page.evaluate(JS, sel))
                if size in ((1280, 560), (812, 375)):
                    page.wait_for_timeout(300)
                    page.screenshot(path=str(shots / f"low-window-{size[0]}x{size[1]}-{name}.png"))
                ctx.close()
    browser.close()
