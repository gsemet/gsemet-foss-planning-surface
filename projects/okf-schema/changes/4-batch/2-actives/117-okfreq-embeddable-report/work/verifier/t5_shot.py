from common import *
S="http://127.0.0.1:18652/"
with sync_playwright() as p:
    b=browser(p)
    for site in ("basesite","site"):
        pg=b.new_context(viewport={"width":1280,"height":900}).new_page(); pg.goto(f"{S}{site}/index.html"); pg.wait_for_load_state("networkidle")
        el=pg.locator(".req-example").first; el.scroll_into_view_if_needed(); el.screenshot(path=f"evidence/home-example-{site}.png")
        pg.goto(f"{S}{site}/Core/StRS-CORE-001/index.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
        pg.locator(".ucd").screenshot(path=f"evidence/ucd-{site}.png")
        print(site, pg.evaluate("(()=>{const e=document.querySelector('pre.mermaid');const c=getComputedStyle(e);return [e.getAttribute('data-processed'),c.padding,c.backgroundColor,c.borderTopWidth,c.fontSize]})()"))
    b.close()
