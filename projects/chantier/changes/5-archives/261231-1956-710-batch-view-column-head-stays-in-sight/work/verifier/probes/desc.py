# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Two facts of the PR text: the head's height with the 22px and the 34px mark; the legend tip at 900x400."""
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

HEAD = "(() => { const h = document.querySelector('.batch .gstuck .bhd').getBoundingClientRect(); const m = document.querySelector('.batch .gstuck .btitle .mark').getBoundingClientRect(); return { head: [Math.round(h.width), Math.round(h.height)], mark: Math.round(m.width) }; })()"
TIP = """() => { const t = document.getElementById('lgtip'); const s = getComputedStyle(t); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < 0.5) return 'not shown';
  const r = t.getBoundingClientRect(); const y = r.bottom - 8; const at = document.elementFromPoint(r.left + 40, y);
  return { top: Math.round(r.top), bottom: Math.round(r.bottom), barTop: Math.round(document.querySelector('.bnav').getBoundingClientRect().top), lastLineSeen: !!at && t.contains(at), main: Math.round(document.querySelector('.main').scrollTop) }; }"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for tab in ("graph", "dag"):
        with page_of(br, "375t", "a") as page:
            open_tab(page, tab, "a")
            print(tab, "375t as shipped", page.evaluate(HEAD))
            page.evaluate("(() => { const m = document.querySelector('.batch .gstuck .btitle .mark'); m.style.width = m.style.height = '34px'; })()")
            page.wait_for_timeout(300)
            print(tab, "375t mark set to 34px", page.evaluate(HEAD))
    with page_of(br, "900low", "a") as page:
        open_tab(page, "graph", "a")
        b = page.locator("[aria-describedby=lgtip]").first.bounding_box()
        page.mouse.move(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        page.wait_for_timeout(700)
        print("900low hover", page.evaluate(TIP))
        for i in range(8):
            page.mouse.wheel(0, 20)
            page.wait_for_timeout(450)
            print("900low wheel", (i + 1) * 20, page.evaluate(TIP))
    br.close()
