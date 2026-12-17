# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
def row(tag, p):
    g = geom(p); me = m(p)
    print(f"{tag:28s} cols={g['cols']} cut={g['cut'][:3]} arrows={g['arrows']} off={g['arrowsOff']} lanesOutsideCol={g['lanesOut']} spread={tops(me)} docX={me['docScrollX']} pressed={p.evaluate('document.querySelector(\"[data-narrow]\")?.getAttribute(\"aria-pressed\")')} wide={p.evaluate('localStorage.getItem(\"batchGraphWidthMany\")')} - disabled:{p.evaluate('[...document.querySelectorAll(\"[data-zoom]\")].map(b=>b.dataset.zoom+(b.disabled?\"(off)\":\"\")).join(\",\")')}")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    print("storage keys", p.evaluate("Object.keys(localStorage)"))
    row("start (400)", p)
    for i in range(6):
        if p.is_disabled('[data-zoom=out]'): print("  (− is disabled)"); break
        p.click('[data-zoom=out]'); p.wait_for_timeout(500); row(f"click − #{i+1}", p)
    for i in range(7):
        if p.is_disabled('[data-zoom=in]'): print("  (+ is disabled)"); break
        p.click('[data-zoom=in]'); p.wait_for_timeout(500); row(f"click + #{i+1}", p)
    p.click('[data-narrow]'); p.wait_for_timeout(500); row("Narrow columns", p)
    p.click('[data-narrow]'); p.wait_for_timeout(500); row("Wide columns (again)", p)
    # ctrl wheel
    pos_before = p.evaluate("window.visualViewport.scale")
    p.mouse.move(500, 500); p.keyboard.down("Control")
    for i in range(4):
        p.mouse.wheel(0, 50); p.mouse.wheel(0, 50); p.wait_for_timeout(600); row(f"ctrl+wheel down #{i+1}", p)
    for i in range(5):
        p.mouse.wheel(0, -50); p.mouse.wheel(0, -50); p.wait_for_timeout(600); row(f"ctrl+wheel up #{i+1}", p)
    p.keyboard.up("Control")
    print("page zoom scale before/after", pos_before, p.evaluate("window.visualViewport.scale"), "innerWidth", p.evaluate("innerWidth"))
    # preventDefault on ctrl wheel?
    print("ctrl wheel default prevented:", p.evaluate("""new Promise(r=>{const bx=document.querySelector('.gbox'); const ev=new WheelEvent('wheel',{deltaY:50,ctrlKey:true,bubbles:true,cancelable:true,clientX:500,clientY:500}); bx.dispatchEvent(ev); r(ev.defaultPrevented)})"""))
    p.wait_for_timeout(500)
    # plain wheel scrolls
    t0 = m(p)["scrollTop"]; p.mouse.wheel(0, 100); p.wait_for_timeout(400); print("plain wheel scroll", t0, "->", m(p)["scrollTop"])
    # reload keeps width
    p.click('[data-narrow]'); p.wait_for_timeout(500); wcol = geom(p)["cols"]; print("before reload", wcol)
    p.reload(); p.wait_for_selector(".gbox"); p.wait_for_timeout(3500); print("after reload", geom(p)["cols"], p.evaluate('localStorage.getItem("batchGraphWidthMany")'))
    p.screenshot(path=str(HERE / "p5.png"))
    b.close()
