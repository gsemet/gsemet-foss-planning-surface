from common import *
import difflib
S="http://127.0.0.1:18652/"
with sync_playwright() as p:
    b=browser(p); pg=b.new_context(viewport={"width":1280,"height":900}).new_page()
    out={}
    for site in ("basesite","site"):
        pg.goto(f"{S}{site}/Core/StRS-CORE-001/index.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
        out[site]=(pg.inner_text("body"), pg.evaluate("[...document.querySelectorAll('html, html *')].map(e=>e.tagName+'.'+(e.getAttribute('class')||'')+'#'+(e.id||''))"))
    print("\n".join(list(difflib.unified_diff(out["basesite"][0].splitlines(), out["site"][0].splitlines(), lineterm="",n=0))[:20]))
    print("\n".join(list(difflib.unified_diff(out["basesite"][1], out["site"][1], lineterm="",n=0))[:20]))
    b.close()
