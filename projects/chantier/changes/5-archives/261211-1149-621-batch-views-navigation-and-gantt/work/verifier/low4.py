# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A phone in landscape (812x375, touch) and a short desktop window: real wheel and finger input, can
the user bring the Timeline into the window? The Graph tab beside it, head only."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, SEL, WT, board, context, open_tab  # noqa: E402

JS = """(s) => { const m = document.querySelector('.main'), b = document.querySelector(s); const r = b && b.getBoundingClientRect();
  return { main: [m.clientHeight, m.scrollHeight, Math.round(m.scrollTop)], doc: document.scrollingElement.scrollTop, box: r && [Math.round(r.top), Math.round(r.bottom)], window: innerHeight }; }"""


def swipe_up(page, cdp, x, y, by):
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, 11):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y - by * i / 10}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    page.wait_for_timeout(700)


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, checkout in (("before", BASE), ("after", WT)):
        with board(checkout) as (url, surface):
            sel = SEL["timeline"] if name == "after" else ".tl"
            for tab in ("timeline", "graph") if name == "after" else ("timeline",):
                ctx = context(browser, (812, 375), )
                ctx.close()
                ctx = browser.new_context(viewport={"width": 812, "height": 375}, is_mobile=True, has_touch=True, reduced_motion="reduce", locale="en-US", timezone_id="UTC")
                page = ctx.new_page()
                from board import ds
                ctx.clock.set_fixed_time(ds.CLOCK)
                ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
                ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
                open_tab(page, url, tab)
                s = sel if tab == "timeline" else ".graph"
                print(name, tab, "812x375 touch, loaded:", page.evaluate(JS, s))
                cdp = ctx.new_cdp_session(page)
                for _ in range(8):
                    swipe_up(page, cdp, 500, 330, 250)
                print(name, tab, "after 8 finger swipes up:", page.evaluate(JS, s))
                page.mouse.move(500, 300)
                for _ in range(8):
                    page.mouse.wheel(0, 300)
                    page.wait_for_timeout(100)
                page.wait_for_timeout(500)
                print(name, tab, "then 8 wheel turns:", page.evaluate(JS, s))
                ctx.close()
    browser.close()
