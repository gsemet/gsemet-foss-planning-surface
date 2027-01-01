# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

HEADS = """() => [...document.querySelectorAll('.bhd')].map((h) => ({ tag: h.querySelector('.btitle').tagName, project: h.querySelector('.bpn').textContent,
  batch: h.querySelector('.bbn').textContent, state: h.querySelector('.bst').className, word: h.querySelector('.bstw').textContent,
  glyph: h.querySelector('.bst svg, .bst .g, .bst > :first-child').outerHTML.length, count: h.querySelector('.bcount').textContent, spend: h.querySelector('.bspend').textContent,
  links: h.querySelectorAll('a').length }))"""
BAND = """() => { const band = document.querySelector('.band[data-band="progress"]').getBoundingClientRect();
  const head = document.querySelector('.batch .bhd').getBoundingClientRect(); const nav = document.querySelector('.bnav').getBoundingClientRect();
  const floor = nav.height ? nav.top : innerHeight; const b = document.querySelector('[data-recentre]');
  return { off: Math.round((band.top + band.height / 2 - (head.bottom + floor) / 2) * 10) / 10, band: Math.round(band.height), area: Math.round(floor - head.bottom),
    follow: b && b.getAttribute('data-on'), recentreShown: !!(b && b.getClientRects().length) }; }"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    print("--- C3")
    for lang in ("en", "fr"):
        for size in ("375t", "1400"):
            with page_of(br, size, lang=lang) as page:
                ds.goto(page, URLS["a"], "batches", "*")
                page.wait_for_selector(".batches .bcol .graph")
                ds.settle(page)
                cols = {h["project"]: h for h in page.evaluate(HEADS)}
            for project, h in cols.items():
                with page_of(br, "375t", lang=lang) as page:
                    for tab in ("graph", "dag"):
                        open_tab(page, tab, project=project)
                        mine = page.evaluate(HEADS)
                        same = len(mine) == 1 and all(mine[0][k] == h[k] for k in h if k not in ("tag", "links"))
                        print(lang, size, project, tab, "equal" if same else "DIFFERENT", "heads:", len(mine))
                        print("    batches", h)
                        print("    batch  ", mine[0])
    for tab in ("graph", "dag"):
        for size in ("1400",):
            with page_of(br, size) as page:
                open_tab(page, tab)
                print("wide", tab, "heads:", page.evaluate("document.querySelectorAll('.bhd').length"),
                      "stay:", page.evaluate("!!document.querySelector('.batch.stay')"))
    for tab in ("kanban", "timeline", "gantt", "cards"):
        with page_of(br, "375t") as page:
            open_tab(page, tab)
            print("narrow", tab, "heads:", page.evaluate("document.querySelectorAll('.bhd').length"), "stay:", page.evaluate("!!document.querySelector('.batch.stay')"))

    print("--- C6")
    for size in ("375t", "375p", "700", "900", "900t"):
        with page_of(br, size) as page:
            open_tab(page, "graph")
            page.wait_for_timeout(600)
            print(size, "open", page.evaluate(BAND), "scroll", vs(page, "[Math.round(e.scrollTop), e.scrollHeight - e.clientHeight, e.className]"))
            floor = page.evaluate("(() => { const n = document.querySelector('.bnav').getBoundingClientRect(); return (n.height ? n.top : innerHeight); })()")
            y = int(floor - 30)
            if page._touch:
                for _ in range(8):
                    swipe(page, 180, y, 200)
            else:
                gesture(page, 3000, y=y)
            page.wait_for_timeout(600)
            print(size, "after own scroll", page.evaluate(BAND), "scroll", vs(page, "Math.round(e.scrollTop)"))
            btn = page.locator("[data-recentre]").first
            if btn.is_visible():
                btn.click()
                page.wait_for_timeout(900)
                print(size, "recentre", page.evaluate(BAND), "scroll", vs(page, "Math.round(e.scrollTop)"))
            # kept place over a change of tab and back
            page.locator('[data-tab="kanban"]').click(); page.wait_for_timeout(900)
            page.locator('[data-tab="graph"]').click(); page.wait_for_timeout(1200)
            print(size, "back from kanban", page.evaluate(BAND), "scroll", vs(page, "Math.round(e.scrollTop)"))
    br.close()
