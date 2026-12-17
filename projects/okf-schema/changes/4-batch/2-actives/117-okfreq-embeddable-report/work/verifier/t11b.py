import json
from playwright.sync_api import sync_playwright
from common import EXE
H="http://127.0.0.1:18653/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE); ctx=b.new_context(viewport={"width":500,"height":900}); pg=ctx.new_page()
    for bp in ("index.html","Core/index.html","Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html"):
        pg.goto(H+bp); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(800)
        print("narrow",bp,"overflow-x:",pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth"), "header height", pg.evaluate("document.querySelector('.site-header').getBoundingClientRect().height"))
    pg.goto(H+"Core/index.html"); pg.screenshot(path="evidence/agent11-scope-dark-500.png", full_page=True)
    pg.goto(H+"Core/StRS-CORE-001/index.html"); pg.wait_for_timeout(1200)
    print("tooltip:",pg.evaluate("(()=>{const t=document.querySelector('.mermaidTooltip');if(!t)return null;const c=getComputedStyle(t);return [c.opacity,c.position,c.borderTopLeftRadius]})()"))
    pg.click("#search-open"); pg.fill("#q","test"); pg.wait_for_timeout(300)
    print("search 'test' results:",pg.evaluate("[...document.querySelectorAll('#results a')].map(a=>a.textContent.slice(0,70))"))
    pg.keyboard.press("Escape")
    # Core scope page wide, compare list of use cases layout
    pg.set_viewport_size({"width":1280,"height":900}); pg.goto(H+"Core/index.html"); pg.screenshot(path="evidence/agent11-scope-dark-1280.png", full_page=True)
    print("scope page .blist present:",pg.evaluate("document.querySelectorAll('.blist').length"),"; .line present:",pg.evaluate("document.querySelectorAll('.line').length"))
    b.close()
