# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
def W(p): return p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.offsetWidth)")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(4000)
    p.evaluate("window.__w=[]; window.addEventListener('wheel',e=>window.__w.push([e.ctrlKey,e.deltaY,e.defaultPrevented]))")
    for dy in (100,100,-100,-100,-100,-100):
        box = p.query_selector('.gbox').bounding_box(); p.mouse.move(box["x"]+300, box["y"]+300)
        p.keyboard.down("Control")
        for _ in range(3): p.mouse.wheel(0,dy); p.wait_for_timeout(40)
        p.keyboard.up("Control"); p.wait_for_timeout(700)
        print("ctrl+wheel", dy, W(p))
    print(p.evaluate("window.__w"), "scale", p.evaluate("visualViewport.scale"))
    st=p.evaluate("document.querySelector('.gbox').scrollTop"); p.mouse.wheel(0,200); p.wait_for_timeout(400); print("plain wheel scrollTop", st, "->", p.evaluate("document.querySelector('.gbox').scrollTop"), W(p))
    b.close()
