# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
INFO = "(()=>{const bx=document.querySelector('.gbox');return {fill:document.querySelector('.batch').classList.contains('fill'),paged:document.querySelector('.gview').classList.contains('paged'),vframe:!!document.querySelector('.vframe'),prsBelow:document.querySelector('.prs').getBoundingClientRect().top>=document.querySelector('.gview').getBoundingClientRect().bottom-1, prsBeside:document.querySelector('.prs').getBoundingClientRect().left>=bx.getBoundingClientRect().right-1}})()"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
    for w, h in ((1400,860),(900,800),(1400,860),(375,812),(1400,860)):
        p.set_viewport_size({"width": w, "height": h}); p.wait_for_timeout(1500)
        me = m(p); print(w, p.evaluate(INFO), "delta", round(me["delta"],1), "navigations:", p.evaluate("performance.getEntriesByType('navigation').length"), "docX", me["docScrollX"])
    # tab switch: Timeline then back; following only while open tab
    b.close()
