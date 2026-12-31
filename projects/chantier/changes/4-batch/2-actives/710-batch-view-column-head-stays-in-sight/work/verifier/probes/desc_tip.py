# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The legend tip at 900x400, mouse: is its last line ever seen while the pointer stays on it?"""
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

TIP = """() => { const t = document.getElementById('lgtip'); const s = getComputedStyle(t); const b = document.querySelector('[aria-describedby=lgtip]').getBoundingClientRect();
  const r = t.getBoundingClientRect(); const at = document.elementFromPoint(r.left + 40, r.bottom - 8);
  return { shown: !(s.visibility === 'hidden' || s.display === 'none' || +s.opacity < 0.5), button: [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)], top: Math.round(r.top), bottom: Math.round(r.bottom), barTop: Math.round(document.querySelector('.bnav').getBoundingClientRect().top), lastLineSeen: !!at && t.contains(at), main: Math.round(document.querySelector('.main').scrollTop) }; }"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for how in ("hover, pointer on the button", "hover, pointer then on the tip", "keyboard focus"):
        with page_of(br, "900low", "a") as page:
            open_tab(page, "graph", "a")
            page.mouse.move(1, 1)
            page.evaluate("document.querySelector('.main').scrollTop = 0")
            page.evaluate("document.activeElement && document.activeElement.blur()")
            page.wait_for_timeout(250)
            q = page.evaluate("(() => { const r = document.querySelector('[aria-describedby=lgtip]').getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; })()")
            if how == "keyboard focus":
                page.keyboard.press("Tab")
                page.evaluate("document.querySelector('[aria-describedby=lgtip]').focus({ focusVisible: true })")
            else:
                page.mouse.move(q["x"], q["y"])
            page.wait_for_timeout(700)
            print(how, "open", page.evaluate(TIP))
            if how == "hover, pointer then on the tip":
                page.mouse.move(q["x"], q["y"] + 150, steps=20)
                page.wait_for_timeout(500)
                print(how, "moved", page.evaluate(TIP))
            for i in range(6):
                page.mouse.wheel(0, 30)
                page.wait_for_timeout(500)
                print(how, "wheel", (i + 1) * 30, page.evaluate(TIP))
    br.close()
