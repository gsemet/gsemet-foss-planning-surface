# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
R = {}
FP = "() => document.querySelector('.app').hasAttribute('data-fullpage')"
FS = "() => ({fp: document.querySelector('.app').hasAttribute('data-fullpage'), fsEl: document.fullscreenElement && document.fullscreenElement.tagName, enabled: document.fullscreenEnabled, btns: [...document.querySelectorAll('.vctl [data-fullpage], .vctl [data-browserfs]')].map(b => b.dataset.key + ':' + b.getAttribute('aria-pressed') + ':' + b.getAttribute('aria-label'))})"
def scenario(ds, b, url):
    # 2: Escape order
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page(); errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    for tab in ("gantt", "timeline"):
        ds.goto(page, url, f"batch&t={tab}", "shop-api"); ds.settle(page)
        page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
        # open the file panel by clicking a CR row/chip
        sel = "[data-key^='gantt-open-']" if tab == "gantt" else "[data-key^='tl-open-'], .tl-labels [data-key*='open'], [data-key^='timeline-open'], .tl [data-open]"
        n = page.locator(sel).count()
        R[f"{tab} opener count"] = n
        if tab == "timeline":
            R["tl opener keys"] = page.evaluate("() => [...document.querySelectorAll('.tl [data-key]')].map(e => e.dataset.key).filter(k => /open/.test(k)).slice(0,4)")
            sel = "[data-key*='open']"
        if tab == "gantt": page.locator(sel).first.click()
        else: page.evaluate("() => document.querySelector('[data-open]').click()")
        page.wait_for_timeout(1200)
        R[f"{tab} panel open"] = page.evaluate("() => ({panel: !!document.querySelector('.pbody'), fp: document.querySelector('.app').hasAttribute('data-fullpage'), "
            "above: (() => { const p = document.querySelector('.pbody'); if (!p) return null; const r = p.getBoundingClientRect(); const e = document.elementFromPoint(r.left + r.width/2, r.top + 40); return p.contains(e); })()})")
        page.keyboard.press("Escape"); page.wait_for_timeout(700)
        R[f"{tab} after esc1"] = page.evaluate("() => ({panel: !!document.querySelector('.pbody'), fp: document.querySelector('.app').hasAttribute('data-fullpage')})")
        page.keyboard.press("Escape"); page.wait_for_timeout(700)
        R[f"{tab} after esc2"] = page.evaluate("() => ({panel: !!document.querySelector('.pbody'), fp: document.querySelector('.app').hasAttribute('data-fullpage')})")
    # 3: real browser full screen
    ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    R["fs normal page buttons"] = page.evaluate(FS)
    page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
    R["fs in fullpage"] = page.evaluate(FS)
    page.locator("[data-browserfs]").first.click(); page.wait_for_timeout(1000)
    R["fs entered"] = page.evaluate(FS)
    page.locator("[data-browserfs]").first.click(); page.wait_for_timeout(1000)
    R["fs left by button"] = page.evaluate(FS)
    page.locator("[data-browserfs]").first.click(); page.wait_for_timeout(1000)
    R["fs entered again"] = page.evaluate(FS)
    page.evaluate("() => document.exitFullscreen()"); page.wait_for_timeout(1000)   # what the browser's Escape does
    R["fs left as browser Escape"] = page.evaluate(FS)
    page.locator("[data-browserfs]").first.click(); page.wait_for_timeout(1000)
    page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(800)
    R["leave fullpage while in browser fs"] = page.evaluate(FS)
    R["pageerrors"] = errs
    c.close()
    # absent when fullscreenEnabled false
    c = ctx(ds, b, 1400, 860, clock=False)
    c.add_init_script("Object.defineProperty(Document.prototype, 'fullscreenEnabled', {get: () => false, configurable: true});")
    page = c.new_page(); ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
    R["fullscreenEnabled=false"] = page.evaluate(FS); c.close()
    # refused request
    c = ctx(ds, b, 1400, 860, clock=False)
    c.add_init_script("Element.prototype.requestFullscreen = function() { return Promise.reject(new TypeError('denied')); };")
    page = c.new_page(); errs = []; page.on("pageerror", lambda e: errs.append(str(e))); logs = []; page.on("console", lambda m: logs.append(m.text) if m.type == "error" else None)
    ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
    page.locator("[data-browserfs]").first.click(); page.wait_for_timeout(800)
    R["refused"] = [page.evaluate(FS), errs, logs]
    # sync throw
    c.close()
    # leave by history Back while in full page; ctrl+wheel
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page()
    ds.goto(page, url, "home", "shop-api"); ds.settle(page)
    page.locator("[data-key=nav-batch]").first.click(); ds.settle(page)
    page.get_by_role("tab", name="Gantt").click(); page.wait_for_timeout(600)
    h0 = page.evaluate("history.length"); u0 = page.url
    page.keyboard.down("Control"); 
    box = page.locator("[data-pan-box]").first.bounding_box(); page.mouse.move(box["x"] + 400, box["y"] + 100)
    for _ in range(3): page.mouse.wheel(0, -120); page.wait_for_timeout(250)
    page.keyboard.up("Control"); page.wait_for_timeout(400)
    R["ctrl+wheel"] = [u0[-40:], page.url[-50:], h0, page.evaluate("history.length")]
    page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(500)
    page.go_back(); page.wait_for_timeout(800)
    R["history back in full page"] = [page.evaluate(FP), page.url[-40:]]
    c.close()
    for k, v in R.items(): print("==", k, json.dumps(v))
serve(sys.argv[1], scenario)
