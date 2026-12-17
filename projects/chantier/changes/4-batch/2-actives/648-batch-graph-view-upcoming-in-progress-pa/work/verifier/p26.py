# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batch&t=gantt", "shop-api"); p.wait_for_timeout(4000)
    G = "document.querySelector('.gscroll')"
    print("box", p.evaluate(f"[{G}.scrollWidth,{G}.clientWidth,{G}.scrollLeft]"))
    for i in range(2):
        if p.is_enabled("[data-zoom=in]"): p.click("[data-zoom=in]"); p.wait_for_timeout(500)
    print("after + box", p.evaluate(f"[{G}.scrollWidth,{G}.clientWidth,{G}.scrollLeft]"), "pan right shown", p.is_visible("[data-pan=right]"))
    box = p.query_selector(".gscroll").bounding_box(); y = box["y"]+box["height"]-30; x0=box["x"]+box["width"]/2
    p.mouse.move(x0+100, y); p.mouse.down(); p.mouse.move(x0-100, y, steps=8); p.mouse.up(); p.wait_for_timeout(300)
    print("drag ->", p.evaluate(f"{G}.scrollLeft"))
    p.mouse.move(x0, y); p.keyboard.down("Control")
    for _ in range(3): p.mouse.wheel(0,-100); p.wait_for_timeout(40)
    p.keyboard.up("Control"); p.wait_for_timeout(500); print("ctrl wheel: scale", p.evaluate("visualViewport.scale"), "scrollWidth", p.evaluate(f"{G}.scrollWidth"))
    n = p.evaluate("document.querySelectorAll('.gscroll svg path').length"); print("arrows", n, "dashed", p.evaluate("[...document.querySelectorAll('.gscroll svg path')].filter(a=>getComputedStyle(a).strokeDasharray!=='none').length"))
    p.hover("text=CR-142"); p.wait_for_timeout(300); print("hover: dim/highlight classes", p.evaluate("[...new Set([...document.querySelectorAll('.gscroll *')].flatMap(e=>[...e.classList]).filter(c=>/dim|light|hl/.test(c)))]"))
    p.screenshot(path=str(HERE/"evidence"/"after"/"r4-gantt-zoomed.png"))
    b.close()
