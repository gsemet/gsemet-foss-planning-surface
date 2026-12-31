# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa
Q = """() => { const m = document.querySelector('.main'); const u = document.querySelector('.gunder'); const n = document.querySelector('.bnav').getBoundingClientRect();
  const r = u.getBoundingClientRect(); const floor = n.height ? n.top : innerHeight; const h = document.querySelector('.batch .bhd').getBoundingClientRect();
  return { low: m.hasAttribute('data-low'), main: m.clientHeight, headBottom: Math.round(h.bottom), underTop: Math.round(r.top), underBottom: Math.round(r.bottom), floor: Math.round(floor),
    visible: Math.round(Math.min(r.bottom, floor) - h.bottom), mainPadBottom: getComputedStyle(m).paddingBottom, mainScroll: m.scrollHeight - m.clientHeight }; }"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for width, touch, heights in ((375, True, (640, 650, 660, 700, 812)), (900, False, (540, 560, 620, 640, 700)), (320, True, (568, 700, 812))):
        for h in heights:
            with page_of(b, (width, h, touch)) as page:
                open_tab(page, "graph")
                page.wait_for_timeout(300)
                print(width, h, page.evaluate(Q))
    b.close()
