# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
SCR = "(()=>{const sc=document.querySelector('main.main');return Math.round(sc.scrollTop)})()"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 375, 812, touch=True); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
    cdp = c.new_cdp_session(p)
    print("start", p.evaluate(SCR), m(p)["following"], p.evaluate("getComputedStyle(document.querySelector('main.main')).touchAction+' '+getComputedStyle(document.querySelector('.gbox')).touchAction"))
    for y, d in ((600, -300),(600, 300)):
        cdp.send("Input.synthesizeScrollGesture", {"x": 187, "y": y, "yDistance": d, "gestureSourceType": "touch", "speed": 800, "preventFling": True})
        p.wait_for_timeout(1000)
        me = m(p); print("swipe", d, "->", p.evaluate(SCR), "following", me["following"], "recentre", me["recentreVisible"]["vis"])
    mutate("shop-api", "CR-145", status="blocked"); p.wait_for_timeout(4000)
    print("after change", p.evaluate(SCR), m(p)["following"], "(at its own place: stays)")
    mutate("shop-api", "CR-145", status="working"); p.wait_for_timeout(2500)
    p.click("[data-recentre]"); p.wait_for_timeout(500); me = m(p); print("after Recentre", p.evaluate(SCR), "delta", round(me["delta"],1), "following", me["following"])
    b.close()
