# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
E = HERE / "evidence" / "after"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batch&t=gantt", "shop-api"); p.wait_for_timeout(4000)
    info = p.evaluate("""(()=>{const g=document.querySelector('.gantt, .gbox, [data-view=gantt]'); 
      return {cls:[...document.querySelectorAll('[class*=gantt]')].slice(0,4).map(e=>e.className), bars:document.querySelectorAll('[class*=gantt] [data-id], .gbar, .bar').length, svgpaths:document.querySelectorAll('[class*=gantt] svg path').length, badges:document.querySelectorAll('[class*=gantt] .badge, [class*=gantt] .tag').length, dashedMet:[...document.querySelectorAll('[class*=gantt] svg path')].map(a=>getComputedStyle(a).strokeDasharray).filter(x=>x!=='none').length}})()""")
    print(info)
    sel = p.evaluate("(()=>{for (const e of document.querySelectorAll('*')) { const cs=getComputedStyle(e); if ((cs.overflowX==='auto'||cs.overflowX==='scroll') && e.scrollWidth>e.clientWidth+20 && e.clientHeight>200) return e.className }})()")
    print("scroll box", sel)
    if sel:
        box = p.query_selector("." + sel.split()[0]).bounding_box()
        before = p.evaluate(f"document.querySelector('.{sel.split()[0]}').scrollLeft")
        p.mouse.move(box["x"]+box["width"]/2, box["y"]+box["height"]-20); p.mouse.down(); p.mouse.move(box["x"]+box["width"]/2-120, box["y"]+box["height"]-20, steps=8); p.mouse.up(); p.wait_for_timeout(300)
        print("drag scrollLeft", before, "->", p.evaluate(f"document.querySelector('.{sel.split()[0]}').scrollLeft"))
    p.screenshot(path=str(E / "r4-gantt.png"))
    b.close()
