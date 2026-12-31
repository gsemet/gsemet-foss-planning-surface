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
    print("--- C4")
    with page_of(br, "375t") as page:
        open_tab(page, "dag")
        box = "document.querySelector('.dagbox')"
        print("box width/content", page.evaluate(f"[{box}.clientWidth, {box}.scrollWidth]"), rects(page, [HEAD]))
        b = page.evaluate(f"(() => {{ const r = {box}.getBoundingClientRect(); return [r.right - 30, Math.min(r.bottom, 700) - 30, r.top]; }})()")
        # sideways by finger
        cdp = page.context.new_cdp_session(page)
        y = int(b[1])
        for _ in range(4):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": 340, "y": y}]})
            for i in range(1, 13):
                cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": 340 - 25 * i, "y": y}]})
                page.wait_for_timeout(16)
            cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            page.wait_for_timeout(300)
        print("after finger sideways scrollLeft", page.evaluate(f"{box}.scrollLeft"), rects(page, [HEAD]))
        page.evaluate(f"{box}.scrollLeft = {box}.scrollWidth"); page.wait_for_timeout(200)
        print("sideways end", page.evaluate(f"{box}.scrollLeft"), rects(page, [HEAD]))
        steps = []
        for direction in ("out", "in"):
            for _ in range(12):
                c = page.locator(f'.batch .vbar [data-zoom="{direction}"]')
                if not c.count() or not c.is_enabled():
                    break
                c.click(); page.wait_for_timeout(300)
                print(" zoom", direction, rects(page, [HEAD])[HEAD], "stage width", page.evaluate(f"{box}.scrollWidth"))

    print("--- C5 menus, file panel, tooltips")
    for size in ("375t", "900", "900low", "375low"):
        for tab, card in (("graph", ".batch .graph .node"), ("dag", ".batch .dagnode")):
            with page_of(br, size) as page:
                open_tab(page, tab)
                set_scroll(page, 0.5)
                menu = page.locator('.head [data-menu="toggle"]').locator("visible=true")
                if menu.count():
                    menu.first.click(); page.wait_for_timeout(500)
                    print(size, tab, "project menu", page.evaluate(ON_TOP, '.menu[role="menu"]'))
                    page.keyboard.press("Escape"); page.wait_for_timeout(300)
                pill = page.locator('[data-key="plansync-pill"], [data-key="plansync-dot"]').locator("visible=true")
                if pill.count():
                    pill.first.click(); page.wait_for_timeout(500)
                    print(size, tab, "sync panel", page.evaluate(ON_TOP, ".apop"))
                    page.keyboard.press("Escape"); page.wait_for_timeout(300)
                set_scroll(page, 0.5)
                # a card of the drawing that is in sight under the head
                xy = page.evaluate("""(s) => { const h = document.querySelector('.batch .bhd').getBoundingClientRect(); const n = document.querySelector('.bnav').getBoundingClientRect(); const floor = n.height ? n.top : innerHeight;
                  for (const c of document.querySelectorAll(s)) { const r = c.getBoundingClientRect(); const x = Math.max(r.left, 0) + 30, y = r.top + 20; if (y > h.bottom + 5 && y < floor - 5 && x < innerWidth - 20) { const at = document.elementFromPoint(x, y); if (c.contains(at)) return [x, y]; } } return null; }""", card)
                if not xy:
                    print(size, tab, "no card in sight"); continue
                page.mouse.click(*xy); page.wait_for_timeout(1200)
                sel = page.evaluate("(() => { const e = document.querySelector('.panel.open'); return e ? '.panel.open' : null; })()")
                print(size, tab, "file panel", page.evaluate(ON_TOP, ".panel.open") if sel else "did not open")
                page.screenshot(path=str(SHOTS / f"panel-{tab}-{size}.png"), animations="disabled", caret="hide")
    # title-row tooltips over the head
    for size in ("900", "375t"):
        with page_of(br, size) as page:
            open_tab(page, "graph")
            tips = page.evaluate("[...document.querySelectorAll('.titlerow [data-tip], .titlerow .tip, .titlerow [role=tooltip], .titlerow .hovertip')].map((e) => e.className)")
            print(size, "tip nodes", tips)
            for sel in (".titlerow :text('States and arrows')", ".titlerow :text('Stack')"):
                loc = page.locator(sel).first
                if loc.count():
                    loc.hover(); page.wait_for_timeout(500)
                    info = page.evaluate("""() => { const h = document.querySelector('.batch .bhd').getBoundingClientRect(); const out = [];
                      for (const e of document.querySelectorAll('.titlerow *')) { const s = getComputedStyle(e); if ((s.position === 'absolute' || s.position === 'fixed') && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.5) { const r = e.getBoundingClientRect(); if (r.height > 30) { let n = 0, bad = 0; for (let y = Math.max(r.top,0) + 4; y < Math.min(r.bottom, innerHeight) - 4; y += 8) for (let x = Math.max(r.left,0) + 6; x < Math.min(r.right, innerWidth) - 6; x += 12) { s.pointerEvents; const at = document.elementFromPoint(x, y); n++; if (!e.contains(at)) bad++; } out.push({ cls: e.getAttribute('class'), box: [r.left, r.top, r.width, r.height].map(Math.round), reachesHead: r.bottom > h.top, pe: s.pointerEvents, n, bad }); } } } return out; }""")
                    page.screenshot(path=str(SHOTS / f"tip-{size}-{sel.split(chr(39))[1].split()[0]}.png"), animations="disabled", caret="hide")
                    print(size, "hover", sel, info[:4])

    print("--- C7")
    for size in ("375t", "900"):
        for tab in ("graph", "dag"):
            with page_of(br, size) as page:
                open_tab(page, tab)
                outer = rects(page, [".batch .vbar", HEAD])
                page.locator(".batch .vbar [data-fullpage]").click(); page.wait_for_timeout(800)
                on = page.evaluate("!!document.querySelector('.app[data-fullpage]')")
                box = "document.querySelector('.batch .gbox')"
                dims = page.evaluate(f"[{box}.clientHeight, {box}.scrollHeight]")
                page.evaluate(f"(() => {{ const b = {box}; b.scrollTop = (b.scrollHeight - b.clientHeight) / 2; }})()"); page.wait_for_timeout(300)
                r = rects(page, [".batch .vbar", HEAD, ".batch .gbox", ".batch .glegend"])
                hit = page.evaluate("""() => ['.batch .bhd', '.batch .vbar [data-fullpage]', '.batch .vbar [data-zoom="out"]', '.batch .vbar [data-zoom="in"]'].map((s) => { const e = document.querySelector(s); const q = e.getBoundingClientRect(); const at = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return e === at || e.contains(at); })""")
                page.screenshot(path=str(SHOTS / f"full-{tab}-{size}.png"), animations="disabled", caret="hide")
                measure = "document.querySelector('.batch .bcol, .batch .dagstage').getBoundingClientRect().width"
                w0 = page.evaluate(measure)
                zo = page.locator('.batch .vbar [data-zoom="out"]')
                zi = page.locator('.batch .vbar [data-zoom="in"]')
                seq = [("enabled", zo.is_enabled(), zi.is_enabled())]
                if zo.is_enabled():
                    zo.click(); page.wait_for_timeout(500); seq.append(("after -", page.evaluate(measure)))
                if zi.is_enabled():
                    zi.click(); page.wait_for_timeout(500); seq.append(("after +", page.evaluate(measure)))
                after_zoom = rects(page, [HEAD])[HEAD]
                page.locator(".batch .vbar [data-fullpage]").click(); page.wait_for_timeout(900)
                back = rects(page, [".batch .vbar", HEAD, ".titlerow"])
                print(tab, size, "on", on, "box h/content", dims, "\n   in full page:", r, "hits", hit, "\n   width", w0, seq, "head after zoom", after_zoom,
                      "\n   left:", not page.evaluate("!!document.querySelector('.app[data-fullpage]')"), "before", outer, "back", back, "scroller", vs(page, "[e.className, Math.round(e.scrollTop)]"))
    br.close()
