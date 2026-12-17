# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx

STATE = """() => {
 const app = document.querySelector('.app');
 const vis = s => { const e = document.querySelector(s); if(!e) return 'absent'; const b=e.getBoundingClientRect(); if(!b.width||!b.height) return 'hidden';
   const f = document.querySelector('.vframe, .gview, .gframe, .bframe');
   const el = document.elementFromPoint(Math.min(innerWidth-1,Math.max(0,b.left+b.width/2)), Math.min(innerHeight-1,Math.max(0,b.top+b.height/2)));
   return el && f && f.contains(el) ? 'covered' : 'VISIBLE'; };
 const box = document.querySelector('[data-pan-box]');
 const btn = document.querySelector('[data-fullpage]:not(.app)') ;
 const fr = document.querySelector('.app[data-fullpage] .vframe, .app[data-fullpage] .gview, .app[data-fullpage] .gframe');
 const r = fr && fr.getBoundingClientRect();
 return {fp: app.hasAttribute('data-fullpage'), pressed: btn?.getAttribute('aria-pressed'), label: btn?.getAttribute('aria-label'), title: btn?.title,
   side: vis('aside.side'), crumbs: vis('.crumbs'), bnav: vis('.bnav'), phonebar: vis('.phonebar'), head: vis('#head'),
   frame: r && [r.x,r.y,r.width,r.height].map(Math.round), win: [innerWidth, innerHeight],
   box: box && {sl: Math.round(box.scrollLeft), st: Math.round(box.scrollTop), cw: box.clientWidth, ch: box.clientHeight},
   pageScroll: Math.round(document.querySelector('.app').scrollTop), winScroll: Math.round(scrollY),
   btns: [...document.querySelectorAll('.vctl button')].map(b => b.dataset.key + (b.disabled?'(dis)':'')).join(',') };
}"""

def scenario(ds, b, url):
    out = {}
    for (w, h) in ((1400, 860), (375, 812)):
        c = ctx(ds, b, w, h)
        page = c.new_page()
        views = [("batch&t=timeline", "shop-api", "timeline"), ("batch&t=gantt", "shop-api", "gantt"),
                 ("batch&t=kanban", "shop-api", "kanban"), ("batch&t=graph", "shop-api", "graph"),
                 ("batches", "*", "batches")]
        for view, proj, name in views:
            key = f"{w}x{h} {name}"
            ds.goto(page, url, view, proj)
            page.wait_for_selector("[data-pan-box], .vctl", state="attached", timeout=15000)
            ds.settle(page)
            if not page.locator("[data-fullpage]:not(.app)").count():
                out[key] = {"no_fullpage_button": True, "btns": page.evaluate("() => [...document.querySelectorAll('.vctl button')].map(b=>b.dataset.key).join(',')")}
                continue
            btn = page.locator("[data-fullpage]:not(.app)").first
            # a non default zoom + scroll
            z = page.locator("[data-zoom=in]").first
            if z.count() and z.is_enabled():
                z.click(); page.wait_for_timeout(300)
            page.evaluate("() => { const b = document.querySelector('[data-pan-box]'); if (b) { b.scrollLeft = 120; b.scrollTop = 40; } }")
            page.wait_for_timeout(300)
            before = page.evaluate(STATE); urlb = page.url
            btn.scroll_into_view_if_needed(); btn.click(); page.wait_for_timeout(600)
            on = page.evaluate(STATE)
            page.keyboard.press("Escape"); page.wait_for_timeout(500)
            esc = page.evaluate(STATE)
            btn = page.locator("[data-fullpage]:not(.app)").first
            btn.click(); page.wait_for_timeout(500)
            on2 = page.evaluate(STATE)
            page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
            back = page.evaluate(STATE)
            out[key] = {"before": before, "on": on, "afterEscape": esc, "on2": on2, "afterButton": back, "url_before": urlb, "url_after": page.url}
        c.close()
    for k, v in out.items():
        print("==", k); print(json.dumps(v))

serve(sys.argv[1], scenario)
