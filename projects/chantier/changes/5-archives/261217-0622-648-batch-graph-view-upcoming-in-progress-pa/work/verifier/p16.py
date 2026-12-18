# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    for proj,v in (("shop-api","batches"),("shop-api","batch&t=graph"),("mobile-app","batch&b=batch-01&t=graph")):
        goto(p, v, proj); p.wait_for_timeout(4000)
        print(proj, v, p.evaluate("""[...document.querySelectorAll('svg.edges:not(.top) path[data-from]')].map(a=>[a.dataset.from+'>'+a.dataset.to,a.getAttribute('class'),getComputedStyle(a).strokeDasharray])"""))
    c.close()
