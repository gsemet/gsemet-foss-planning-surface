# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
def show(tag, me):
    print(tag, "delta=%.1f" % me["delta"], "top", me["scrollTop"], "/", me["max"], "left", me["boxScrollLeft"], "/", me["boxMaxLeft"], "follow", me["following"], "recentre", me["recentreVisible"]["vis"], "shade", me["shade"])
SH = "(()=>{const f=document.querySelector('.gframe');const g=s=>{const e=f.querySelector('.gshade.'+s);const cs=getComputedStyle(e);return [cs.opacity,cs.pointerEvents,Math.round(e.getBoundingClientRect().height)]};return {top:g('top'),end:g('end')}})()"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1100, 800); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    me = m(p); show("load 1100", me)
    box = p.evaluate("(()=>{const r=document.querySelector('.gbox').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
    print("box", box)
    pts=bgpoints(p); print('bg points',len(pts), pts[:3])
    # sideways drag
    show("before sideways drag", m(p))
    x0,y0=pts[len(pts)//2][:2]; print("start",x0,y0,pts[len(pts)//2][2]); p.mouse.move(x0,y0)
    p.mouse.down(); p.mouse.move(x0-200, y0, steps=8); p.mouse.up(); p.wait_for_timeout(400)
    show("after sideways drag from y=520", m(p))
    # shadow classification
    print("shade elements", p.evaluate(SH))
    mutate("shop-api", "CR-149", status="merged" if False else "working"); p.wait_for_timeout(4000)
    show("after change (sideways dragged, must follow)", m(p)); print(states(p))
    p.screenshot(path=str(HERE/"p3.png"))
    b.close()
