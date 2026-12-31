# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Does a finger swipe over the drawing scroll, on the head build (a) and the base (o)?"""
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

STATE = """([x, y]) => { const e = document.elementFromPoint(x, y);
  const chain = []; for (let a = e; a; a = a.parentElement) { const s = getComputedStyle(a);
    if (s.touchAction !== 'auto' || s.overscrollBehaviorY !== 'auto' || /auto|scroll/.test(s.overflowY) || /auto|scroll/.test(s.overflowX))
      chain.push([a.tagName + '.' + [...a.classList].join('.'), s.touchAction, s.overscrollBehaviorX + '/' + s.overscrollBehaviorY, s.overflowX + '/' + s.overflowY, a.scrollHeight - a.clientHeight]); }
  return [e.tagName + '.' + e.getAttribute('class'), chain]; }"""
TOPS = """() => ({ main: Math.round(document.querySelector('.main').scrollTop),
  under: Math.round(document.querySelector('.gunder')?.scrollTop ?? -1), gbox: Math.round(document.querySelector('.gbox').scrollTop),
  doc: Math.round(document.scrollingElement.scrollTop) })"""

def swipe(page, x, y, dy):
    cdp = page.context.new_cdp_session(page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, 21):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y - dy * i / 20}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    cdp.detach()
    page.wait_for_timeout(700)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for side in ("a", "o"):
        for size in ("375t", "375low", "900t"):
            for tab in ("graph", "dag"):
                with page_of(b, size, side) as page:
                    open_tab(page, tab, side)
                    h = page.viewport_size["height"]
                    g = page.evaluate("(() => { const r = document.querySelector('.gbox').getBoundingClientRect(); return [r.top, r.bottom]; })()")
                    y = int(min(g[1], h - 80) - 20)
                    before = page.evaluate(TOPS)
                    info = page.evaluate(STATE, [180, y])
                    swipe(page, 180, y, 150)
                    mid = page.evaluate(TOPS)
                    gesture(page, 150, x=180, y=y)
                    print(side, size, tab, "y", y, "start", before, "swipe", mid, "gesture", page.evaluate(TOPS))
                    if size == "375t":
                        print("   at point:", info)
    b.close()
