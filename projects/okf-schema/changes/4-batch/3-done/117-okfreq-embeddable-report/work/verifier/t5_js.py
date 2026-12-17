from common import *
with sync_playwright() as p:
    b=browser(p)
    for v in ("base_after","noview_after","noscript"):
        ctx=b.new_context(java_script_enabled=False, viewport={"width":1200,"height":900}); pg=ctx.new_page(); pg.goto(url(v,"Core/StRS-CORE-001/"))
        print("JS off",v,"text length",len(pg.inner_text(".okfreq-report")),"h1",pg.inner_text(".okfreq-report h1"),"| play visible:",pg.is_visible("[data-play]"),"| play hidden attr",pg.evaluate("document.querySelector('[data-play]').hidden"),"| mermaid text visible:",pg.is_visible("pre.mermaid"),"| retired shown",pg.evaluate("[...document.querySelectorAll('.retired')].map(e=>getComputedStyle(e).display!=='none')"))
        if v=="base_after": pg.screenshot(path="evidence/js-off-usecase.png", full_page=True)
        ctx.close()
    # nocss: what delivered appearance is left
    ctx=b.new_context(viewport={"width":1200,"height":900}); pg=ctx.new_page(); pg.goto(url("nocss","Core/StRS-CORE-001/"))
    print("nocss wrapper", pg.evaluate("(()=>{const c=getComputedStyle(document.querySelector('.okfreq-report'));return [c.fontFamily,c.color,c.backgroundColor,c.getPropertyValue('--okfreq-ink')]})()"))
    print("nocss .brow/eyebrow/.sw bg", pg.evaluate("['.eyebrow','.sw','.brow','.hint','.btn'].map(s=>{const e=document.querySelector('.okfreq-report '+s);if(!e)return s+' none';const c=getComputedStyle(e);return [s,c.fontFamily.slice(0,30),c.backgroundColor,c.borderTopWidth,c.padding]})"))
    pg.screenshot(path="evidence/nocss-usecase.png", full_page=True)
    # svg vs list by width
    for vw in (1200,500):
        pg.set_viewport_size({"width":vw,"height":900}); print("nocss",vw,"svg display",pg.evaluate("getComputedStyle(document.querySelector('svg.metro')).display"),"list",pg.evaluate("getComputedStyle(document.querySelector('.metro-list')).display"))
    b.close()
