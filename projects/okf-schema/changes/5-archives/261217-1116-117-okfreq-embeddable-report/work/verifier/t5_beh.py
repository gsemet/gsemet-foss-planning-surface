from common import *
def open_ctx(b, **kw):
    ctx=b.new_context(viewport={"width":1200,"height":900}, **kw); pg=ctx.new_page(); errs=[]
    pg.on("pageerror", lambda e: errs.append("pageerror:"+str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.on("requestfailed", lambda r: errs.append("reqfail:"+r.url))
    pg.on("response", lambda r: errs.append(f"HTTP{r.status}:{r.url}") if r.status>=400 else None)
    return ctx,pg,errs
def vis(pg,sel): return pg.evaluate("s=>{const e=document.querySelector(s);return e?!e.hidden&&getComputedStyle(e).display!=='none':null}",sel)
def retired_shown(pg): return pg.evaluate("[...document.querySelectorAll('.okfreq-report .retired')].map(e=>getComputedStyle(e).display!=='none')")
with sync_playwright() as p:
    b=browser(p)
    for variant in ("base_after","base_before","wrap_after","nocss","nocss_gen","gen_noview_after"):
        print("=====",variant)
        ctx,pg,errs=open_ctx(b)
        U=lambda pgp: url(variant,pgp)
        pg.goto(U("Core/StRS-CORE-001/"))
        print(" retired initial:",retired_shown(pg))
        pg.check("#history"); print(" History on:",retired_shown(pg))
        pg.goto(U("Core/SwRS-CORE-001/")); print(" next page, History kept (checked):",pg.is_checked("#history"),retired_shown(pg), "localStorage",pg.evaluate("localStorage.getItem('okfreq-history')"))
        pg.uncheck("#history"); print(" History off:",retired_shown(pg), pg.evaluate("localStorage.getItem('okfreq-history')"))
        pg.goto(U("Core/StRS-CORE-001/")); print(" off kept:",pg.is_checked("#history"))
        # search by button
        print(" search open before:",vis(pg,"#search"))
        pg.click("#search-open"); print(" button opens:",vis(pg,"#search"), "focus is q:", pg.evaluate("document.activeElement.id"))
        pg.keyboard.press("Escape"); print(" Escape closes:",not vis(pg,"#search"))
        pg.evaluate("document.activeElement&&document.activeElement.blur()"); pg.keyboard.press("/"); print(" / opens:",vis(pg,"#search"))
        pg.fill("#q","export"); pg.wait_for_timeout(200)
        print(" results:",pg.evaluate("[...document.querySelectorAll('#results a')].map(a=>a.textContent.slice(0,40)+' -> '+a.getAttribute('href'))")[:4])
        if variant=="base_after": pg.screenshot(path="evidence/search-open-base.png")
        pg.click("#results a >> nth=0"); pg.wait_for_load_state("load"); print(" followed result ->", pg.url.split("/hosts/")[1])
        # no hist: retired hidden by default and search "x" with retired
        print(" errors:",errs)
        # Play
        pg.goto(U("Core/StRS-CORE-001/")); pg.click("[data-play]"); pg.wait_for_timeout(700)
        print(" Play: tok", pg.evaluate("(()=>{const t=document.querySelector('.tok');return t.getAttribute('class')+' cx='+t.getAttribute('cx')})()"), "svg playing", pg.evaluate("document.querySelector('svg.metro').getAttribute('class')"))
        pg.wait_for_timeout(2500); print(" Play end tok class", pg.evaluate("document.querySelector('.tok').getAttribute('class')"))
        print(" errors total:",errs); ctx.close()
    # slash off
    print("===== slashoff")
    ctx,pg,errs=open_ctx(b); pg.goto(url("slashoff","Core/StRS-CORE-001/")); pg.keyboard.press("/"); pg.wait_for_timeout(100)
    print(" / pressed: search visible",vis(pg,"#search"),"host handler count",pg.evaluate("window.hostSlash"))
    pg.click("#search-open"); print(" button opens",vis(pg,"#search")); pg.keyboard.press("Escape"); print(" Escape closes", not vis(pg,"#search")); print(errs); ctx.close()
    # default slash host handler too
    ctx,pg,errs=open_ctx(b); pg.goto(url("base_after","Core/")); pg.keyboard.press("/"); print("===== default: / opens", vis(pg,"#search"), "hostSlash", pg.evaluate("window.hostSlash")); ctx.close()
    # no controls / some
    for v in ("noctl","somectl_hist","somectl_btn"):
        ctx,pg,errs=open_ctx(b); pg.goto(url(v,"Core/StRS-CORE-001/")); pg.keyboard.press("/")
        print("=====",v,"retired hidden:",retired_shown(pg),"body text length",pg.evaluate("document.querySelector('.okfreq-report').innerText.length"),"/ opened search:",vis(pg,"#search"),"hostSlash",pg.evaluate("window.hostSlash"))
        if v=="somectl_hist": pg.check("#history"); print("  hist on:",retired_shown(pg))
        if v=="somectl_btn":
            pg.click("#search-open"); print("  button with no search box: no error")
        print("  errors:",errs); ctx.close()
    # JS off
    for v in ("base_after","noview_after","noscript"):
        ctx,pg,errs=open_ctx(b, java_script_enabled=False); pg.goto(url(v,"Core/StRS-CORE-001/"))
        print("===== JS off",v,"text length",pg.evaluate("1") if False else len(pg.inner_text(".okfreq-report")),"play visible:",pg.is_visible("[data-play]"), "play display", pg.evaluate("getComputedStyle(document.querySelector('[data-play]')).display"),"play hidden attr", pg.evaluate("document.querySelector('[data-play]').hidden"), "retired", retired_shown(pg))
        ctx.close()
    b.close()
