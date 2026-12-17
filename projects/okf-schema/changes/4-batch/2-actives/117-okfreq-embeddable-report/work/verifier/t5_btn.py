from common import *
with sync_playwright() as p:
    b=browser(p)
    pg=b.new_context(viewport={"width":1200,"height":900}).new_page(); errs=[]
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url("somectl_btn","Core/StRS-CORE-001/")); 
    print("search visible at load",pg.evaluate("(()=>{const e=document.querySelector('#search');return e&&!e.hidden&&getComputedStyle(e).display!=='none'})()"))
    pg.click("#search-open"); print("button click ok; visible",pg.evaluate("getComputedStyle(document.querySelector('#search')).display"),"errors",errs)
    pg.keyboard.press("Escape"); print("after Escape",pg.evaluate("getComputedStyle(document.querySelector('#search')).display"))
    b.close()
