from common import *
def cs(pg, sel, props, nth=0):
    return pg.evaluate("""([sel,props,n])=>{const e=document.querySelectorAll(sel)[n]; if(!e) return null; const c=getComputedStyle(e); return props.map(p=>c.getPropertyValue(p))}""", [sel, props, nth])
with sync_playwright() as p:
    b = browser(p)
    for order in ("after","before"):
        for vw in (1200,500):
            ctx = b.new_context(viewport={"width": vw, "height": 900}); pg = ctx.new_page()
            errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
            tag=f"[{order} {vw}]"
            # tokens
            pg.goto(url(f"tok_{order}","Core/StRS-CORE-001/"))
            print(tag,"tok: wrapper --okfreq-bg", cs(pg,".okfreq-report",["--okfreq-bg","--okfreq-area-1","--okfreq-c","--okfreq-link"]))
            print(tag,"tok: .sw bg", cs(pg,".okfreq-report .sw",["background-color"]), " a link colour", cs(pg,".okfreq-report .pager a, .okfreq-report .src, .okfreq-report a",["color"]))
            pg.goto(url(f"tok_{order}","Core/")); print(tag,"tok scope page .sw bg",cs(pg,".okfreq-report .sw",["background-color"]), "wrapper bg",cs(pg,".okfreq-report",["background-color"]))
            # search (bg colour use) - open it
            pg.keyboard.press("/"); print(tag,"tok search box bg", cs(pg,"#search",["background-color"]), cs(pg,"#search .box",["background-color"]))
            # classrules
            pg.goto(url(f"cls_{order}","Core/")); 
            print(tag,"cls scope: .brow/.stop padding?", cs(pg,".okfreq-report .eyebrow",["font-size"]), cs(pg,".okfreq-report .lead",["font-size"]), cs(pg,".okfreq-report .hint",["border-top-width","font-size"]))
            pg.goto(url(f"cls_{order}","Core/StRS-CORE-001/"))
            print(tag,"cls uc: .brow padding", cs(pg,".okfreq-report .brow:not(.retired)",["padding-top"]), "hint", cs(pg,".okfreq-report .hint",["border-top-width","font-size"]))
            print(tag,"cls hover .btn bg before hover", cs(pg,".okfreq-report .btn",["background-color"]))
            try:
                pg.hover(".okfreq-report .btn", timeout=3000); print(tag,"cls hover .btn bg", cs(pg,".okfreq-report .btn",["background-color"]))
            except Exception as e: print(tag,"hover fail",str(e)[:80])
            pg.emulate_media(media="print"); print(tag,"cls print brow", cs(pg,".okfreq-report .brow:not(.retired)",["padding-top"]), cs(pg,".okfreq-report .hint",["font-size"])); 
            # print needs History? brow first visible
            # limit / corr
            for v in ("base","limit","corr"):
                pg2 = ctx.new_page(); pg2.goto(url(f"{v}_{order}","Core/StRS-CORE-001/"))
                print(tag, v, "h2", cs(pg2,".okfreq-report h2",["font-size","color"]), "a(:visited? unvisited a)", cs(pg2,".okfreq-report .src, .okfreq-report a",["color","font-size"]), "visitedcheck")
                pg2.close()
            # display while History off
            pg.goto(url(f"disp_{order}","Core/StRS-CORE-001/")); pg.evaluate("localStorage.clear()"); pg.reload()
            print(tag,"disp: History off, .retired display", pg.evaluate("[...document.querySelectorAll('.okfreq-report .retired')].map(e=>getComputedStyle(e).display)"),
                  "non-retired .brow", pg.evaluate("[...document.querySelectorAll('.okfreq-report .brow:not(.retired)')].map(e=>getComputedStyle(e).display)"),
                  "search closed display", cs(pg,"#search",["display"]))
            pg.check("#history"); print(tag,"disp: History on retired display", pg.evaluate("[...document.querySelectorAll('.okfreq-report .retired')].map(e=>getComputedStyle(e).display)"))
            # hide
            pg.goto(url(f"hide_{order}","Core/StRS-CORE-001/")); pg.click("#search-open"); pg.keyboard.press("Escape")
            print(tag,"hide: hint/mapread display", pg.evaluate("[...document.querySelectorAll('.hint,.mapread,.legend')].map(e=>getComputedStyle(e).display)"), "errors", errs)
            pg.click("[data-play]") if pg.is_visible("[data-play]") else print(tag,"hide: play not visible?")
            ctx.close()
    b.close()
