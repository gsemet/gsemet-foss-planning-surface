# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa
HEAD = ".batch .bhd"
ON_TOP = """(s) => { const p = document.querySelector(s); if (!p) return 'absent'; const r = p.getBoundingClientRect();
  let n = 0, bad = 0; const what = new Set(); const h = document.querySelector('.batch .bhd').getBoundingClientRect();
  for (let y = Math.max(r.top, 0) + 3; y < Math.min(r.bottom, innerHeight) - 3; y += 7)
    for (let x = Math.max(r.left, 0) + 6; x < Math.min(r.right, innerWidth) - 6; x += 9) { const at = document.elementFromPoint(x, y); n++;
      if (!p.contains(at)) { bad++; what.add(at && at.tagName + '.' + at.getAttribute('class')); } }
  return { box: [r.left, r.top, r.width, r.height].map(Math.round), overlapsHead: r.top < h.bottom && r.bottom > h.top, points: n, covered: bad, by: [...what].slice(0, 4) }; }"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    print("--- C7")
    for size in ("375t", "900"):
        for tab in ("graph", "dag"):
          for side in ("a", "o"):
            with page_of(br, size, side) as page:
                open_tab(page, tab, side)
                outer = rects(page, [".batch .vbar"] + ([HEAD] if side == "a" else []))
                page.locator(".batch .vbar [data-fullpage]").click(); page.wait_for_timeout(800)
                on = page.evaluate("!!document.querySelector('.app[data-fullpage]')")
                box = "document.querySelector('.batch .gbox')"
                dims = page.evaluate(f"[{box}.clientHeight, {box}.scrollHeight]")
                page.evaluate(f"(() => {{ const b = {box}; b.scrollTop = (b.scrollHeight - b.clientHeight) / 2; }})()"); page.wait_for_timeout(300)
                r = rects(page, [".batch .vbar", ".batch .gbox", ".batch .glegend", ".batch > .prs, .batch .prcol"] + ([HEAD] if side == "a" else []))
                hit = page.evaluate("""() => ['.batch .vbar [data-fullpage]', '.batch .vbar [data-zoom="out"]', '.batch .vbar [data-zoom="in"]'].map((s) => { const e = document.querySelector(s); if (!e) return null; const q = e.getBoundingClientRect(); const at = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return e === at || e.contains(at); })""")
                page.screenshot(path=str(SHOTS / f"full-{side}-{tab}-{size}.png"), animations="disabled", caret="hide")
                measure = "document.querySelector('.batch .bcol, .batch .dagstage').getBoundingClientRect().width"
                w0 = page.evaluate(measure)
                zo = page.locator('.batch .vbar [data-zoom="out"]')
                zi = page.locator('.batch .vbar [data-zoom="in"]')
                seq = [("enabled", zo.is_enabled(), zi.is_enabled())]
                if zo.is_enabled():
                    zo.click(); page.wait_for_timeout(500); seq.append(("after -", page.evaluate(measure)))
                if zi.is_enabled():
                    zi.click(); page.wait_for_timeout(500); seq.append(("after +", page.evaluate(measure)))
                after_zoom = rects(page, [HEAD])[HEAD] if side == "a" else None
                page.locator(".batch .vbar [data-fullpage]").click(); page.wait_for_timeout(900)
                back = rects(page, [".batch .vbar", ".titlerow"] + ([HEAD] if side == "a" else []))
                print(side, tab, size, "on", on, "box h/content", dims, "\n   in full page:", r, "hits", hit, "\n   width", w0, seq, "head after zoom", after_zoom,
                      "\n   left:", not page.evaluate("!!document.querySelector('.app[data-fullpage]')"), "before", outer, "back", back, "scroller", vs(page, "[e.className, Math.round(e.scrollTop)]"))
    br.close()
