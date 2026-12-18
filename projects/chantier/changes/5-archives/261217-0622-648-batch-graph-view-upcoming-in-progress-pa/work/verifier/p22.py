# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(3000)
    print(p.evaluate("[...document.querySelectorAll('[data-zoom]')].map(e=>[e.outerHTML.slice(0,120),e.disabled,e.getAttribute('aria-disabled')])"))
    print(p.evaluate("[...document.querySelectorAll('.bcol,.graph')].map(e=>e.className+':'+e.offsetWidth)+' node '+document.querySelector('.node').offsetWidth"), p.evaluate("Object.entries(localStorage).filter(e=>/idth/.test(e[0]))"))
    for i in range(4):
        if p.is_enabled('[data-zoom=out]'): p.click('[data-zoom=out]'); p.wait_for_timeout(500)
        print("after -", p.evaluate("document.querySelector('.node').offsetWidth"), p.evaluate("[...document.querySelectorAll('[data-zoom]')].map(e=>e.dataset.zoom+':'+e.disabled)"), p.evaluate("Object.entries(localStorage).filter(e=>/idth/.test(e[0]))"))
    p.screenshot(path=str(HERE/"evidence"/"after"/"r4-one-narrow.png"))
    for i in range(6):
        p.click('[data-zoom=in]') if p.is_enabled('[data-zoom=in]') else None; p.wait_for_timeout(500)
        print("after +", p.evaluate("[...document.querySelectorAll('.bcol,.graph')].map(e=>e.className+':'+e.offsetWidth)+' node '+document.querySelector('.node').offsetWidth"), p.evaluate("[...document.querySelectorAll('[data-zoom]')].map(e=>e.dataset.zoom+':'+e.disabled)"))
    box = p.query_selector('.gbox').bounding_box(); p.mouse.move(box["x"]+300, box["y"]+300)
    p.evaluate("window.__w=[]; document.querySelector('.gbox').addEventListener('wheel',e=>window.__w.push([e.ctrlKey,e.defaultPrevented]),true)")
    p.keyboard.down("Control"); p.mouse.wheel(0,100); p.keyboard.up("Control"); p.wait_for_timeout(500)
    print("ctrl wheel", p.evaluate("window.__w"), p.evaluate("[...document.querySelectorAll('.bcol')].map(e=>e.offsetWidth)"))
    b.close()
