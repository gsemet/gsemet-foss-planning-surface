# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
def scenario(ds, b, url):
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page()
    ds.goto(page, url, "home", "shop-api"); ds.settle(page)
    print(page.evaluate("() => [...document.querySelectorAll('aside.side a, aside.side button, [data-nav], [data-view]')].map(e => e.tagName + ' ' + (e.getAttribute('href')||'') + ' ' + (e.dataset.key||'') + ' ' + e.textContent.trim().slice(0,20)).slice(0,40)"))
    c.close()
serve(sys.argv[1], scenario)
