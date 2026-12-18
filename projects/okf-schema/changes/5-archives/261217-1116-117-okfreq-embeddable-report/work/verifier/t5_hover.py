from common import *
with sync_playwright() as p:
    b = browser(p); pg=b.new_context(viewport={"width":1200,"height":900}).new_page()
    for order in ("after","before"):
      for v in ("base","limit","corr"):
        pg.goto(url(f"{v}_{order}","Core/"))
        sel=".okfreq-report a"
        pg.hover(sel)
        print(order, v, "hover a:", pg.evaluate("s=>{const e=document.querySelector(s);const c=getComputedStyle(e);return [c.color,c.fontSize]}",sel))
    b.close()
