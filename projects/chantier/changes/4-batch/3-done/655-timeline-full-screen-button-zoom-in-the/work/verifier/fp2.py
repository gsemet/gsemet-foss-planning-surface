# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
BOX = """() => { const b = document.querySelector('[data-pan-box]'); return b && {sl: Math.round(b.scrollLeft), st: Math.round(b.scrollTop), sw: b.scrollWidth, sh: b.scrollHeight, cw: b.clientWidth, ch: b.clientHeight}; }"""
def scenario(ds, b, url):
    mode = sys.argv[2]
    for (w, h) in ((1400, 860), (375, 812)):
        c = ctx(ds, b, w, h); page = c.new_page()
        for view, proj, name in [("batch&t=timeline","shop-api","timeline"),("batch&t=gantt","shop-api","gantt"),("batch&t=kanban","shop-api","kanban"),("batch&t=graph","shop-api","graph"),("batches","*","batches")]:
            ds.goto(page, url, view, proj); ds.settle(page)
            page.evaluate("() => { const b = document.querySelector('[data-pan-box]'); if (b) { b.scrollLeft = 30; b.scrollTop = 20; } }")
            page.wait_for_timeout(300)
            r = {"start": page.evaluate(BOX)}
            if mode == "fullpage":
                page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(600); r["on"] = page.evaluate(BOX)
                page.keyboard.press("Escape"); page.wait_for_timeout(600); r["back"] = page.evaluate(BOX)
            else:  # a plain resize, as the base has it
                page.set_viewport_size({"width": w, "height": h + 100}); page.wait_for_timeout(600); r["on"] = page.evaluate(BOX)
                page.set_viewport_size({"width": w, "height": h}); page.wait_for_timeout(600); r["back"] = page.evaluate(BOX)
            print(f"{w}x{h} {name}", json.dumps(r))
        c.close()
serve(sys.argv[1], scenario)
