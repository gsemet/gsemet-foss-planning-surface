# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    me = m(p); print(json.dumps({k: me[k] for k in me if k != 'bands'})); print("band spread (top, height, n):", tops(me)); print(me['bands'])
    b.close()
