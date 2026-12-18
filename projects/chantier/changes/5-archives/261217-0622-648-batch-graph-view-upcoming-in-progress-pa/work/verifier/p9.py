# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
import sys
W = int(sys.argv[2]) if len(sys.argv) > 2 else 1400
CTL = "[...document.querySelectorAll('.vbar button, .vctl button')].map(b=>(b.dataset.pan||b.dataset.zoom||(b.hasAttribute('data-narrow')?'narrow':'recentre'))+':'+(b.hidden||getComputedStyle(b).display=='none'?'hidden':b.disabled?'grey':'on')).join(' ')"
def row(tag, p):
    g = geom(p); me = m(p)
    print(f"{tag:14s} box={p.evaluate('document.querySelector(\".gbox\").clientWidth')} gin={p.evaluate('[...new Set([...document.querySelectorAll(".gbox .band .gin")].map(e=>Math.round(e.getBoundingClientRect().width)))]')} cut={g['cut'][:2]} arrows={g['arrows']} off={g['arrowsOff']} head={bool(p.query_selector('.bhd'))} ctl[{p.evaluate(CTL)}] paged={me['paged']} delta={me['delta']:.1f} shade={me['shade']} pref={p.evaluate('localStorage.getItem(\"chantier.batchGraphWidthOne\")')}")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, W, 860); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
    row("load", p)
    for i in range(5):
        if p.is_disabled('[data-zoom=in]'): print("  (+ grey)"); break
        p.click('[data-zoom=in]'); p.wait_for_timeout(500); row(f"+ #{i+1}", p)
    for i in range(6):
        if p.is_disabled('[data-zoom=out]'): print("  (− grey)"); break
        p.click('[data-zoom=out]'); p.wait_for_timeout(500); row(f"− #{i+1}", p)
    p.click('[data-zoom=in]'); p.wait_for_timeout(500); row("+ once", p)
    p.reload(); p.wait_for_selector(".gbox"); p.wait_for_timeout(2500); row("after reload", p)
    p.screenshot(path=str(HERE / f"p9-{W}.png"))
    print("narrow button:", p.query_selector('[data-narrow]') is not None)
    b.close()
