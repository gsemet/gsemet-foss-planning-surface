# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa
TIP = """() => { const t = document.getElementById('lgtip'); const s = getComputedStyle(t); const r = t.getBoundingClientRect(); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < 0.5) return 'not shown';
  const h = (document.querySelector('.batch .bhd') || document.body).getBoundingClientRect(); const floor = document.querySelector('.bnav').getBoundingClientRect().top || innerHeight; const by = new Set(); let n = 0, bad = 0;
  for (let y = Math.max(r.top,0) + 4; y < Math.min(r.bottom, floor) - 4; y += 7) for (let x = Math.max(r.left,0) + 6; x < Math.min(r.right, innerWidth) - 6; x += 9) { const at = document.elementFromPoint(x, y); n++; if (!t.contains(at)) { bad++; by.add(at && at.tagName + '.' + at.getAttribute('class')); } }
  return { box: [r.left, r.top, r.width, r.height].map(Math.round), headTop: Math.round(h.top), overHead: r.bottom > h.top, n, bad, by: [...by].slice(0, 3) }; }"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for side in ("a", "o"):
        for size in ("900low", "375low"):
            with page_of(br, size, side) as page:
                open_tab(page, "graph", side)
                for top in (0, 30, 60, 90, 120, 150, 180, 220, 260):
                    page.mouse.move(1, 1)
                    page.evaluate(f"document.activeElement && document.activeElement.blur(); document.querySelector('.main').scrollTop = {top}"); page.wait_for_timeout(250)
                    q = page.evaluate("(() => { const b = document.querySelector('[aria-describedby=lgtip]'); const r = b.getBoundingClientRect(); const x = r.left + r.width/2, y = r.top + r.height/2; return { x, y, hit: b.contains(document.elementFromPoint(x, y)) }; })()")
                    if not q["hit"]:
                        continue
                    page.mouse.move(q["x"], q["y"]); page.wait_for_timeout(600)
                    print(side, size, "main.scrollTop", top, page.evaluate(TIP))
            with page_of(br, size, side) as page:
                open_tab(page, "graph", side)
                read = "[document.querySelector('.main').scrollTop, scrollY, document.querySelector('.titlerow').getBoundingClientRect().top]"
                before = page.evaluate(read)
                page.locator('.head [data-menu="toggle"]').first.click(); page.wait_for_timeout(900)
                opened = page.evaluate(read)
                page.keyboard.press("Escape"); page.wait_for_timeout(900)
                print(side, size, "open project menu: [main, window, title top] before", before, "open", opened, "closed", page.evaluate(read))
    br.close()
