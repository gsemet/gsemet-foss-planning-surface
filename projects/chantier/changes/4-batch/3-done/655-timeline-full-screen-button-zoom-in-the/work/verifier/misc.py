# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx

def zq(page):
    from urllib.parse import urlparse, parse_qs
    q = parse_qs(urlparse(page.url).query)
    return {k: v[0] for k, v in q.items() if k in ("t", "z", "v")}

def widthinfo(page):
    return page.evaluate("""() => { const b = document.querySelector('[data-pan-box]'); const g = document.querySelector('.gt, .tl, .bkanban'); return {sw: b && b.scrollWidth, cw: b && b.clientWidth, vars: g && g.getAttribute('data-vars')}; }""")

def scenario(ds, b, url):
    R = {}
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page()
    logs = []
    page.on("console", lambda m: logs.append((m.type, m.text)) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: logs.append(("pageerror", str(e))))
    # ---- 4: z in the address
    ds.goto(page, url, "batch&t=timeline", "shop-api"); ds.settle(page)
    R["tl_default"] = [zq(page), widthinfo(page)]
    base = page.url
    ds.goto(page, url, "home", "shop-api"); ds.settle(page)
    page.locator("[data-key=nav-batch]").first.click(); ds.settle(page)
    page.locator("[data-key*=tab-timeline], [data-tab=timeline]").first.count()
    R["tab_keys"] = page.evaluate("() => [...document.querySelectorAll('[role=tab], .tabs button')].map(e => (e.dataset.key||'') + '|' + e.textContent.trim().slice(0,12))")
    page.wait_for_selector("[data-zoom=in]", timeout=15000)
    start_url = page.url; hl0 = page.evaluate("history.length")
    R["start_url_tab"] = zq(page)
    # three zoom steps in the active tab
    for i in range(3):
        btn = page.locator("[data-zoom=in]").first
        if btn.is_enabled(): btn.click(); page.wait_for_timeout(350)
        R[f"zoom_step_{i+1}"] = [zq(page), page.evaluate("history.length")]
    R["hist_len_before_after"] = [hl0, page.evaluate("history.length")]
    zoomed_url = page.url
    # reload
    page.reload(); ds.settle(page); page.wait_for_selector("[data-zoom=in]", timeout=15000)
    R["after_reload"] = [zq(page), widthinfo(page)]
    # new tab with the copied address
    p2 = c.new_page(); p2.goto(zoomed_url); ds.settle(p2); p2.wait_for_selector("[data-zoom=in]", timeout=15000)
    R["copied_address_tab"] = [zq(p2), widthinfo(p2)]
    p2.close()
    # Back leaves the page (not the zoom)
    page.go_back(); page.wait_for_timeout(800)
    R["after_back"] = zq(page); R["after_back_url"] = page.url[-50:]
    c.close()
    # ---- clamp and ignore
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page()
    for q, tabsel in (("batch&t=gantt&z=99", "gantt"), ("batch&t=gantt&z=0.1", "gantt"), ("batch&t=gantt&z=abc", "gantt"), ("batch&t=timeline&z=99", "tl"), ("batch&t=timeline&z=0.0001", "tl"), ("batch&t=timeline&z=zzz","tl"),
                      ("batch&t=kanban&z=10", "k"), ("batch&t=kanban&z=400", "k"), ("batch&t=kanban&z=70", "k"), ("batch&t=graph&z=1", "g"), ("batch&t=graph&z=9999", "g"), ("batch&t=graph&z=540","g")):
        ds.goto(page, url, q, "shop-api"); ds.settle(page); page.wait_for_timeout(500)
        R["load " + q] = [zq(page), widthinfo(page)]
    ds.goto(page, url, "batches&z=260", "*"); ds.settle(page); page.wait_for_timeout(500)
    R["load batches z=260"] = [zq(page), widthinfo(page)]
    ds.goto(page, url, "batches", "*"); ds.settle(page)
    R["load batches default"] = [zq(page), widthinfo(page)]
    # a tab change drops z
    ds.goto(page, url, "batch&t=gantt&z=3", "shop-api"); ds.settle(page); page.wait_for_timeout(400)
    R["gantt z=3"] = [zq(page), widthinfo(page)]
    tabs = page.evaluate("() => [...document.querySelectorAll('[data-tab], [role=tab]')].map(e => e.getAttribute('data-tab') + '|' + e.textContent.trim())")
    R["tabs"] = tabs
    page.get_by_role("tab", name="Kanban").click(); page.wait_for_timeout(600)
    R["after_tab_change_to_kanban"] = zq(page)
    page.get_by_role("tab", name="Timeline").click(); page.wait_for_timeout(600)
    R["after_tab_change_to_timeline"] = [zq(page), widthinfo(page)]
    c.close()
    R["console"] = logs
    for k, v in R.items(): print("==", k, json.dumps(v))
serve(sys.argv[1], scenario)
