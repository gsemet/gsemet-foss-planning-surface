# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vlib import serve, ctx
TAG = sys.argv[2]; OUT = Path(__file__).parent / "evidence"
def snap(page, name):
    page.screenshot(path=str(OUT / f"{name}-{TAG}.png"), animations="disabled", caret="hide"); print("wrote", name, TAG)
def scenario(ds, b, url):
    c = ctx(ds, b, 1400, 860); page = c.new_page()
    ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    snap(page, "gantt-1400x860")
    c.close()
    c = ctx(ds, b, 1400, 600); page = c.new_page()
    ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    page.evaluate("() => { const b = document.querySelector('[data-scroll=gantt]'); b.scrollTop = b.scrollHeight; }"); page.wait_for_timeout(500)
    snap(page, "gantt-1400x600-scrolled-bottom")
    page.evaluate("() => { const b = document.querySelector('[data-scroll=gantt]'); b.scrollTop = 120; }"); page.wait_for_timeout(500)
    snap(page, "gantt-1400x600-scrolled-120")
    c.close()
    if TAG.startswith("f6e2f36"):
        for (w, h, n) in ((1400, 860, "desktop"), (375, 812, "phone")):
            c = ctx(ds, b, w, h); page = c.new_page()
            ds.goto(page, url, "batch&t=timeline", "shop-api"); ds.settle(page)
            page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(700)
            snap(page, f"timeline-fullpage-{w}x{h}")
            c.close()
        c = ctx(ds, b, 375, 812); page = c.new_page()
        ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
        page.locator("[data-fullpage]:not(.app)").first.click(); page.wait_for_timeout(700)
        snap(page, "gantt-fullpage-375x812")
        c.close()
serve(sys.argv[1], scenario)
