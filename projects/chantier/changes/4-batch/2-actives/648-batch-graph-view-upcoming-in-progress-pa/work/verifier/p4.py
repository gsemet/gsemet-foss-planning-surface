# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
def pos(p):
    me = m(p); return (me["scrollTop"], me["boxScrollLeft"], me["following"], me["shade"])
SH = "(()=>{const f=document.querySelector('.gframe');const g=s=>{const e=f.querySelector('.gshade.'+s);return +getComputedStyle(e).opacity};return {shade:f.dataset.shade,top:g('top'),end:g('end')}})()"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1100, 800); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    # 4: drag from background both ways
    pts = bgpoints(p); x0, y0 = pts[len(pts)//2][:2]
    print("bg start", x0, y0, "pos", pos(p))
    p.mouse.move(x0, y0); p.mouse.down(); p.mouse.move(x0 + 5, y0 + 60, steps=6); p.mouse.up(); p.wait_for_timeout(300)
    print("after drag down-ish (+5,+60):", pos(p))
    p.mouse.move(x0, y0); p.mouse.down(); p.mouse.move(x0 - 14, y0 - 60, steps=6); p.mouse.up(); p.wait_for_timeout(300)
    print("after drag (-14,-60):", pos(p))
    # drag from card
    cx, cy, cid = cardpoint(p); before = pos(p)
    p.mouse.move(cx, cy); p.mouse.down(); p.mouse.move(cx - 10, cy - 80, steps=6); p.mouse.up(); p.wait_for_timeout(300)
    print("card", cid, before, "->", pos(p))
    # drag from a link in the head
    lk = p.evaluate("(()=>{const a=document.querySelector('.bhd a');const r=a.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,a.textContent]})()")
    before = pos(p)
    p.mouse.move(lk[0], lk[1]); p.mouse.down(); p.mouse.move(lk[0] - 10, lk[1] + 40, steps=6); p.mouse.up(); p.wait_for_timeout(300)
    print("link", lk[2], before, "->", pos(p), "url", p.url[-60:])
    # button (width button)
    bt = p.evaluate("(()=>{const a=document.querySelector('[data-narrow]');const r=a.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,a.textContent]})()")
    before = pos(p)
    p.mouse.move(bt[0], bt[1]); p.mouse.down(); p.mouse.move(bt[0] - 10, bt[1] + 60, steps=6); p.mouse.up(); p.wait_for_timeout(300)
    print("button", bt[2], before, "->", pos(p))
    # 5: shadows
    p.evaluate("document.querySelector('.gbox').scrollTop=0"); p.wait_for_timeout(300); print("top   :", p.evaluate(SH))
    p.evaluate("document.querySelector('.gbox').scrollTop=100"); p.wait_for_timeout(300); print("mid   :", p.evaluate(SH))
    p.evaluate("(b=>{b.scrollTop=b.scrollHeight})(document.querySelector('.gbox'))"); p.wait_for_timeout(300); print("bottom:", p.evaluate(SH))
    b.close()
