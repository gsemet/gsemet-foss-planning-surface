# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
import json
E = HERE / "evidence" / "after"
def W(p): return p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.offsetWidth)")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(4000)
    seq = [W(p)[0]]
    for _ in range(6):
        if p.is_enabled('[data-zoom=out]'): p.click('[data-zoom=out]'); p.wait_for_timeout(300); seq.append(W(p)[0])
    print("many, - steps:", seq, "out enabled", p.is_enabled('[data-zoom=out]'))
    seq=[]
    for _ in range(6):
        if p.is_enabled('[data-zoom=in]'): p.click('[data-zoom=in]'); p.wait_for_timeout(300); seq.append(W(p)[0])
    print("many, + steps:", seq, "in enabled", p.is_enabled('[data-zoom=in]'))
    p.click('[data-narrow]'); p.wait_for_timeout(300); print("narrow ->", W(p), p.get_attribute('[data-narrow]','aria-pressed'))
    p.click('[data-narrow]'); p.wait_for_timeout(300); print("wide ->", W(p), p.get_attribute('[data-narrow]','aria-pressed'))
    p.click('[data-zoom=out]'); p.wait_for_timeout(300); w=W(p)
    p.reload(); p.wait_for_selector("[data-key]", state="attached"); p.wait_for_timeout(2500); print("kept after reload", w, W(p))
    # ctrl+wheel
    box = p.query_selector('.gbox').bounding_box(); p.mouse.move(box["x"]+300, box["y"]+300)
    before=W(p); p.keyboard.down("Control"); p.mouse.wheel(0,-100); p.keyboard.up("Control"); p.wait_for_timeout(500)
    print("ctrl+wheel", before, "->", W(p), "page scale", p.evaluate("visualViewport.scale"))
    # one project
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(3000)
    seq=[W(p)[0]]
    for _ in range(6):
        if p.is_enabled('[data-zoom=out]'): p.click('[data-zoom=out]'); p.wait_for_timeout(300); seq.append(W(p)[0])
    print("one, - steps:", seq, "box", p.evaluate("document.querySelector('.gbox').clientWidth"))
    seq=[]
    for _ in range(8):
        if p.is_enabled('[data-zoom=in]'): p.click('[data-zoom=in]'); p.wait_for_timeout(300); seq.append(W(p)[0])
    print("one, + steps:", seq, "in enabled", p.is_enabled('[data-zoom=in]'), "narrow btn", p.query_selector('[data-narrow]') is not None, "pan arrows visible", p.evaluate("[...document.querySelectorAll('[data-pan]')].map(e=>e.hidden||getComputedStyle(e).display)"))
    p.screenshot(path=str(E / "r4-batch-graph-one-widest.png"))
    b.close()
