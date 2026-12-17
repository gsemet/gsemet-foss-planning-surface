# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for w,h in ((1400,860),(375,800)):
        c = ctx(b, w, h, touch=(w<500), clock=True); p = c.new_page()
        errs=[]; p.on("pageerror", lambda e: errs.append(str(e)))
        for t in ("graph","timeline","gantt","cards","kanban"):
            goto(p, "batch&b=batch-01&t="+t, "mobile-app"); p.wait_for_timeout(3000)
            print(w, t, p.evaluate("""()=>({fill:!!document.querySelector('.batch.fill'), nodes:document.querySelectorAll('.node').length, scrollY:document.documentElement.scrollHeight-innerHeight, text:(document.querySelector('.gcol')||document.body).innerText.slice(0,90).replace(/\\n/g,' | ')})"""))
        print("errors", errs)
        c.close()
