# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
E = HERE / "evidence" / "after"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batch&t=gantt", "shop-api"); p.wait_for_timeout(4000)
    sel = p.evaluate("(()=>{const l=[...document.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+20&&e.clientHeight>100&&getComputedStyle(e).overflowX!=='visible'); l.forEach((e,i)=>e.dataset.vp='b'+i); return l.map(e=>[e.dataset.vp,e.className,e.scrollWidth,e.clientWidth])})()")
    print("scroll boxes", sel)
    if sel:
        vp = sel[-1][0]
        box = p.query_selector(f"[data-vp={vp}]").bounding_box()
        y = box["y"]+box["height"]-30
        before = p.evaluate(f"document.querySelector('[data-vp={vp}]').scrollLeft")
        p.mouse.move(box["x"]+box["width"]/2+100, y); p.mouse.down(); p.mouse.move(box["x"]+box["width"]/2-100, y, steps=8); p.mouse.up(); p.wait_for_timeout(300)
        print("drag scrollLeft", before, "->", p.evaluate(f"document.querySelector('[data-vp={vp}]').scrollLeft"))
    print("badges", p.evaluate("document.querySelectorAll('.badge, .sb').length"), "arrow paths", p.evaluate("document.querySelectorAll('svg path').length"))
    p.hover("text=CR-142"); p.wait_for_timeout(300)
    p.screenshot(path=str(E / "r4-gantt.png"))
    b.close()
