# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
SCR = "(()=>{const sc=(()=>{for(let e=document.querySelector('.gbox').parentElement;e;e=e.parentElement){const y=getComputedStyle(e).overflowY;if((y==='auto'||y==='scroll')&&e.scrollHeight>e.clientHeight)return e}return document.scrollingElement})();return {tag:sc.tagName+'.'+sc.className, top:Math.round(sc.scrollTop), max:sc.scrollHeight-sc.clientHeight}})()"
def run(name, w, h, touch):
    b = pw.chromium.launch()
    c = ctx(b, w, h, touch=touch); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
    me = m(p); print("==", name, "opens on In progress: delta", round(me["delta"],1), "region", me["region"], "scroller", p.evaluate(SCR))
    # scroll to the PR list
    p.mouse.move(w//2, h//2)
    for _ in range(6): p.mouse.wheel(0, 400); p.wait_for_timeout(150)
    p.wait_for_timeout(500)
    before = p.evaluate(SCR)["top"]; print("   scrolled to PR list: scrollTop", before, "following", m(p)["following"], "Recentre vis", m(p)["recentreVisible"]["vis"])
    mutate("shop-api", "CR-145", status="blocked"); p.wait_for_timeout(4000)
    print("   after a CR changed state: scrollTop", p.evaluate(SCR)["top"], "(must equal)", before, "states", states(p))
    mutate("shop-api", "CR-145", status="working"); p.wait_for_timeout(3000)
    p.screenshot(path=str(HERE / f"p11-{name}.png"))
    c.close(); b.close()
with sync_playwright() as pw:
    run("phone375", 375, 812, True); run("desk900", 900, 800, False); run("desk1200", 1200, 800, False)
