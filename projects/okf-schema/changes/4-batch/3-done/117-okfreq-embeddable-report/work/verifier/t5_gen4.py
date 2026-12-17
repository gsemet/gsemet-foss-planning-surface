from common import *
with sync_playwright() as p:
    b = browser(p); pg = b.new_context(viewport={"width":1200,"height":900}).new_page()
    for v in ("base_after","gen_after"):
        pg.goto(url(v,"Core/StRS-CORE-001/"))
        print(v, pg.evaluate("""()=>['pre.mermaid','.okfreq-report code'].map(s=>{const e=document.querySelector(s);const c=getComputedStyle(e);return [s,c.fontSize,c.fontFamily,c.padding,c.letterSpacing]})"""))
    b.close()
