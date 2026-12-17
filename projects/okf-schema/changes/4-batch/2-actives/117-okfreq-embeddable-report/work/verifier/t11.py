import json, re
from playwright.sync_api import sync_playwright
from common import EXE
H="http://127.0.0.1:18653/"
man=json.load(open("run/chunks/manifest.json",encoding="utf-8"))
paths=[p["body"] for p in man["pages"]]
def lum(c):
    m=re.findall(r"[\d.]+",c)[:3]; r,g,b=[float(x)/255 for x in m]; return .2126*r+.7152*g+.0722*b
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE)
    errs=[]
    def mk(vw=1280, **kw):
        ctx=b.new_context(viewport={"width":vw,"height":900}, **kw); pg=ctx.new_page()
        pg.on("pageerror", lambda e: errs.append("pageerror:"+str(e)))
        pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
        pg.on("response", lambda r: errs.append(f"HTTP{r.status}:{r.url}") if r.status>=400 else None)
        return ctx,pg
    ctx,pg=mk()
    print("== 1 header/footer on every page, History+Search inside header")
    for bp in paths:
        pg.goto(H+bp); pg.wait_for_load_state("networkidle")
        print(bp, pg.evaluate("""()=>({h:!!document.querySelector('body>header.site-header'),f:!!document.querySelector('body>footer.site-footer'),hist:!!document.querySelector('header #history'),sb:!!document.querySelector('header #search-open'),h1:document.querySelectorAll('h1').length,wrap:document.querySelectorAll('.okfreq-report').length})"""))
    print("== 2 serif font")
    for bp in ("Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html","index.html"):
        pg.goto(H+bp); pg.wait_for_load_state("networkidle")
        r=pg.evaluate("""()=>{const out={};for(const e of document.querySelectorAll('body *')){ if(!e.childNodes.length) continue; if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())) continue; const cs=getComputedStyle(e); if(cs.display==='none'||e.closest('svg')||e.closest('[hidden]')) continue; const f=cs.fontFamily; out[f]=(out[f]||0)+1;} return out}""")
        print(bp, r)
    print("== 3 dark/light")
    pg.goto(H+"Core/index.html"); pg.wait_for_load_state("networkidle")
    def theme_snapshot():
        return pg.evaluate("""()=>{const rc=document.querySelector('.okfreq-report');const c=getComputedStyle(rc);return {theme:document.documentElement.dataset.theme,bodyBg:getComputedStyle(document.body).backgroundColor,htmlBg:getComputedStyle(document.documentElement).backgroundColor,area1:c.getPropertyValue('--okfreq-area-1').trim(),ink:c.color,sw:getComputedStyle(document.querySelector('.okfreq-report .sw')).backgroundColor,btn:document.getElementById('theme-toggle').textContent}}""")
    s=theme_snapshot(); print("dark",s,"body lum",round(lum(s['bodyBg']),3),"swatch lum",round(lum(s['sw']),3),"text lum",round(lum(s['ink']),3))
    pg.screenshot(path="evidence/agent11-scope-dark.png", full_page=True)
    pg.click("#theme-toggle"); s2=theme_snapshot(); print("light",s2,"body lum",round(lum(s2['bodyBg']),3),"swatch lum",round(lum(s2['sw']),3),"text lum",round(lum(s2['ink']),3))
    pg.screenshot(path="evidence/agent11-scope-light.png", full_page=True)
    pg.goto(H+"Core/StRS-CORE-001/index.html"); pg.wait_for_load_state("networkidle"); print("light kept on next page:",theme_snapshot()['theme'])
    pg.screenshot(path="evidence/agent11-usecase-light.png", full_page=True)
    pg.click("#theme-toggle"); pg.wait_for_timeout(800)
    print("== 4 columns, 7 diagram")
    for vw in (1280,500):
        pg.set_viewport_size({"width":vw,"height":900}); pg.goto(H+"Core/StRS-CORE-001/index.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1000)
        pg.check("#history")
        r=pg.evaluate("""()=>{const bl=document.querySelector('.okfreq-report .blist');const cs=getComputedStyle(bl);const rows=[...bl.querySelectorAll('.brow')].filter(e=>getComputedStyle(e).display!=='none');return {n:rows.length,display:cs.display,cols:cs.gridTemplateColumns,xs:[...new Set(rows.map(e=>Math.round(e.getBoundingClientRect().left)))]}}""")
        print(vw,"blist",r)
        pg.evaluate("localStorage.setItem('okfreq-history','0')")
        pg.uncheck("#history")
        r=pg.evaluate("""()=>{const bl=document.querySelector('.okfreq-report .blist');const rows=[...bl.querySelectorAll('.brow')].filter(e=>getComputedStyle(e).display!=='none');return {n:rows.length,xs:[...new Set(rows.map(e=>Math.round(e.getBoundingClientRect().left)))],docOverflow:document.documentElement.scrollWidth>document.documentElement.clientWidth}}""")
        print(vw,"History off",r)
        pg.screenshot(path=f"evidence/agent11-usecase-dark-{vw}.png", full_page=True)
    pg.set_viewport_size({"width":1280,"height":900})
    pg.goto(H+"Core/StRS-CORE-001/index.html"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1500)
    print("diagram:",pg.evaluate("""()=>{const n=document.querySelector('pre.mermaid');return {processed:n.getAttribute('data-processed'),svg:!!n.querySelector('svg'),nodes:n.querySelectorAll('.node').length,labels:[...n.querySelectorAll('.nodeLabel')].map(e=>e.textContent),fail:getComputedStyle(document.querySelector('.ucd-fail')).display}}"""))
    pg.click("#theme-toggle"); pg.wait_for_timeout(1500)
    print("diagram after theme change (light):",pg.evaluate("document.querySelector('pre.mermaid svg')?document.querySelector('pre.mermaid').querySelectorAll('.node').length:0"))
    pg.click("#theme-toggle"); pg.wait_for_timeout(1500)
    print("== 5 tests links hidden: visible text/links mentioning test files")
    for bp in paths:
        pg.goto(H+bp); pg.wait_for_load_state("networkidle"); pg.check("#history")
        r=pg.evaluate("""()=>{const vis=e=>{for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x);if(c.display==='none'||c.visibility==='hidden')return false}return true};const out=[];for(const a of document.querySelectorAll('.okfreq-report a, .okfreq-report code, .okfreq-report li')){const t=a.textContent;if(/(^|[\\/_])test|tests\\//i.test(t)&&vis(a)&&!a.closest('pre'))out.push((a.tagName+':'+t).slice(0,90))}
        const links=[...document.querySelectorAll('.okfreq-report a[href]')].filter(a=>/test/i.test(a.getAttribute('href'))&&vis(a)).map(a=>a.getAttribute('href').slice(-70));return {textMentions:[...new Set(out)].slice(0,8),testLinksVisible:links,hiddenLists:document.querySelectorAll('.site-tests,.scn-tests').length}}""")
        print(bp,r)
    print("== 6 square corners")
    for theme in ("dark","light"):
        for bp in ("index.html","Core/index.html","Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html"):
            pg.goto(H+bp); pg.wait_for_load_state("networkidle"); pg.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')"); pg.wait_for_timeout(1200)
            pg.click("#search-open"); pg.fill("#q","export"); pg.wait_for_timeout(200)
            r=pg.evaluate("""()=>{const bad=[];for(const e of document.querySelectorAll('body, body *')){const c=getComputedStyle(e);if(c.display==='none')continue;const rad=['borderTopLeftRadius','borderTopRightRadius','borderBottomLeftRadius','borderBottomRightRadius'].map(k=>c[k]).filter(v=>v!=='0px');if(rad.length)bad.push(e.tagName+'.'+(e.getAttribute('class')||'')+':'+rad[0]);if(e.tagName==='rect'&&(c.rx!=='0px'&&c.rx!=='auto'))bad.push('rect rx '+c.rx)}return [...new Set(bad)].slice(0,8)}""")
            print(theme,bp,"non-square:",r)
            pg.keyboard.press("Escape")
    pg.screenshot(path="evidence/agent11-last.png")
    print("== 8 slash")
    pg.goto(H+"Core/index.html"); pg.wait_for_load_state("networkidle"); pg.keyboard.press("/"); pg.wait_for_timeout(100)
    print("/: report search visible:",pg.evaluate("!document.getElementById('search').hidden"),"| site menu open:",pg.evaluate("document.getElementById('site-menu').open"))
    pg.screenshot(path="evidence/agent11-menu-slash.png")
    pg.keyboard.press("Escape"); pg.click("#search-open"); print("button opens search:",pg.evaluate("!document.getElementById('search').hidden")); pg.keyboard.press("Escape")
    print("== 9 History kept / Search follow")
    pg.check("#history"); pg.goto(H+"Core/SwRS-CORE-001/index.html"); print("history kept:",pg.is_checked("#history"))
    pg.click("#search-open"); pg.fill("#q","rust"); pg.wait_for_timeout(200); pg.click("#results a >> nth=0"); pg.wait_for_load_state("load"); print("followed:",pg.url.replace(H,""))
    print("== 10 links crawl")
    bad=[]; seen=set()
    for bp in paths:
        pg.goto(H+bp)
        for href in pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)"):
            if not href.startswith(H): continue
            u=href.split("#")[0]
            if u in seen: continue
            seen.add(u); r=ctx.request.get(u)
            if r.status>=400: bad.append((bp,u,r.status))
    print("internal links checked",len(seen),"broken",bad)
    print("pages in manifest", len(paths), "all served ok:", all(ctx.request.get(H+x).status==200 for x in paths))
    print("ERRORS:",[e for e in errs if "favicon" not in e])
    b.close()
