from common import *
with sync_playwright() as p:
    b=browser(p)
    for v in ("some_nobox","some_noresults"):
        ctx=b.new_context(); pg=ctx.new_page(); errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(url(v,"Core/StRS-CORE-001/")); pg.keyboard.press("/"); 
        try: pg.click("#search-open",timeout=3000)
        except Exception as e: print("click issue",str(e)[:60])
        pg.check("#history")
        print(v,"search visible after / and button:", pg.evaluate("(()=>{const e=document.getElementById('search');return e?!e.hidden:'no box'})()"), "hostSlash", pg.evaluate("window.hostSlash"), "retired shown w/ history", pg.evaluate("[...document.querySelectorAll('.retired')].map(e=>getComputedStyle(e).display!=='none')"), "errors", errs)
    b.close()
