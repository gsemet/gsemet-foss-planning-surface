from common import *
with sync_playwright() as p:
    b = browser(p); ctx=b.new_context(viewport={"width":1200,"height":900}); pg=ctx.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
    pg.goto(url("hide_after","Core/StRS-CORE-001/"))
    print(pg.evaluate("[...document.querySelectorAll('[data-play]')].map(e=>[e.hidden,getComputedStyle(e).display,e.getBoundingClientRect().width])"))
    pg.click("[data-play]"); pg.wait_for_timeout(1500); print("tok", pg.evaluate("document.querySelector('.tok').getAttribute('class')+' '+document.querySelector('.tok').getAttribute('cx')"), errs)
    # visited
    for v in ("limit_after","corr_after","base_after","limit_before","corr_before"):
        pg.goto(url(v,"Core/")); 
        href=pg.evaluate("document.querySelector('.okfreq-report a').href")
        pg.goto(href); pg.goto(url(v,"Core/"))
        print(v, pg.evaluate("[...document.querySelectorAll('.okfreq-report a:visited, .okfreq-report a')].slice(0,1).map(e=>[e.href,getComputedStyle(e).color,getComputedStyle(e).fontSize])"))
    b.close()
