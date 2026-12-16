# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
E = HERE / "evidence" / "after"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    print("pref keys", p.evaluate("Object.entries(localStorage)"))
    p.click('[data-narrow]'); p.wait_for_timeout(600)
    print("pref keys", p.evaluate("Object.entries(localStorage)"))
    p.screenshot(path=str(E / "batches-narrow-124-pc.png"))
    p.click('[data-zoom=in]'); p.wait_for_timeout(600)
    p.screenshot(path=str(E / "batches-width-180-pc.png"))
    p.click('[data-zoom=in]'); p.wait_for_timeout(600)
    p.screenshot(path=str(E / "batches-width-260-pc.png"))
    b.close()
