# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    # follow only while the Graph tab is open (page narrow)
    c = ctx(b, 900, 800); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
    p.click('[data-tab=kanban]'); p.wait_for_timeout(800)
    top = p.evaluate("document.querySelector('main.main').scrollTop"); 
    print("on kanban, graph mounted:", p.query_selector('.gbox') is not None, "scrollTop", top)
    mutate("shop-api", "CR-145", status="blocked"); p.wait_for_timeout(4000)
    print("after change under another tab: scrollTop", p.evaluate("document.querySelector('main.main').scrollTop"), "(must equal)", top)
    mutate("shop-api", "CR-145", status="working"); p.wait_for_timeout(2000)
    c.close()
    # Batches page at 375 phone
    c = ctx(b, 375, 812, touch=True); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3500)
    info = p.evaluate("""(()=>{const bx=document.querySelector('.gbox');const cs=getComputedStyle(bx);const cols=[...document.querySelectorAll('.bcol')].map(c=>{const r=c.getBoundingClientRect();return [Math.round(r.left),Math.round(r.width),getComputedStyle(c).scrollSnapAlign]});
      const vis=s=>{const e=document.querySelector(s);return e?getComputedStyle(e).display!=='none':null};
      return {snap:cs.scrollSnapType, boxW:bx.clientWidth, cols, zoomOut:vis('[data-zoom=out]'),zoomIn:vis('[data-zoom=in]'),narrow:vis('[data-narrow]'),panL:vis('[data-pan=left]'), maxLeft:bx.scrollWidth-bx.clientWidth, pref:Object.keys(localStorage).filter(k=>/Graph/.test(k))}})()""")
    print("batches 375", info)
    me = m(p); print("  tops spread", tops(me), "delta", round(me["delta"],1))
    # swipe sideways to the next column: snap
    cdp = c.new_cdp_session(p)
    def swipe(x0, x1, y=500, steps=10):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x0, "y": y}]})
        for i in range(1, steps+1):
            cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x0+(x1-x0)*i/steps, "y": y}]}); p.wait_for_timeout(16)
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    swipe(330, 120); p.wait_for_timeout(1200)
    print("  after sideways swipe: boxScrollLeft", m(p)["boxScrollLeft"], "col lefts", p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>Math.round(c.getBoundingClientRect().left))"))
    # columns scroll together vertically
    t0 = m(p)["scrollTop"]; swipe_v = None
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": 187, "y": 600}]})
    for i in range(1, 11): cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": 187, "y": 600 - 25*i}]}); p.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}); p.wait_for_timeout(1000)
    print("  vertical swipe: scrollTop", t0, "->", m(p)["scrollTop"], "bands spread", tops(m(p)))
    p.screenshot(path=str(HERE / "p14-phone-batches.png"))
    c.close(); b.close()
