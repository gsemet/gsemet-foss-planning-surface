# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
out = HERE / "evidence" / "after"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name,(w,h,touch,view,proj) in {"batches-pc-loaded":(1400,860,False,"batches","*"),"batches-phone-loaded":(375,812,True,"batches","*"),"batch-graph-pc-loaded":(1400,860,False,"batch&t=graph","shop-api"),"batch-graph-phone-loaded":(375,812,True,"batch&t=graph","shop-api"),"batch-closed-pc-dashed":(1400,860,False,"batch&b=batch-01&t=graph","mobile-app")}.items():
        c = ctx(b,w,h,touch=touch,clock=True); p=c.new_page()
        goto(p,view,proj); p.wait_for_timeout(4000)
        p.screenshot(path=str(out/f"{name}.png")); c.close()
