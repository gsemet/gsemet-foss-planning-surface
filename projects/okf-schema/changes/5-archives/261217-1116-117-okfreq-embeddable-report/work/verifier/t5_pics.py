from common import *
with sync_playwright() as p:
    b=browser(p)
    for v,vw in (("base_after",1200),("tok_after",1200),("gen_after",500)):
        pg=b.new_context(viewport={"width":vw,"height":900}).new_page(); pg.goto(url(v,"Core/StRS-CORE-001/")); pg.wait_for_load_state("networkidle"); pg.screenshot(path=f"evidence/host-{v}-{vw}.png", full_page=True)
    b.close()
