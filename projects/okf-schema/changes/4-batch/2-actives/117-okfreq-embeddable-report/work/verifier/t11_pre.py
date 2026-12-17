from common import *
S="http://127.0.0.1:18652/"
K=("font-size","line-height","padding-top","padding-left","margin-top","background-color","color","font-family","border-top-color","border-top-left-radius")
JS="""()=>[...document.querySelectorAll('.okfreq-report pre, .okfreq-report pre code, .okfreq-report :not(pre)>code, .okfreq-report blockquote')].map(e=>{const c=getComputedStyle(e);return [e.tagName+'.'+e.className, Object.fromEntries(%s.map(k=>[k,c[k.replace(/-([a-z])/g,(m,x)=>x.toUpperCase())]]))]})""" % list(K)
with sync_playwright() as p:
    b=browser(p)
    for pgname in ("index.html","Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html"):
      for theme in ("dark","light"):
        res={}
        for v in ("agent11orig","agent11head"):
            ctx=b.new_context(viewport={"width":1280,"height":900}); pg=ctx.new_page(); errs=[]
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.add_init_script(f"try{{localStorage.setItem('theme','{theme}')}}catch(e){{}}")
            pg.goto(S+v+"/"+pgname); pg.evaluate(f"document.documentElement.setAttribute('data-theme','{theme}')"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
            res[v]=pg.evaluate(JS)
            if pgname!="Core/SwRS-CORE-001/index.html" and theme=="dark" or (pgname=="index.html" and theme=="light"):
                n=pgname.replace("/","_").replace(".html","")
                loc=pg.locator(".okfreq-report pre").first; loc.scroll_into_view_if_needed()
                pg.screenshot(path=f"evidence/a11-{v[7:]}-{theme}-{n}.png")
            print(pgname,theme,v,"errors",errs)
            ctx.close()
        a,c=res["agent11orig"],res["agent11head"]
        print(pgname,theme,"elements",len(a),len(c))
        seen=set()
        for (ta,oa),(tb,ob) in zip(a,c):
            for k in K:
                if oa[k]!=ob[k] and (ta,k) not in seen: seen.add((ta,k)); print("   ",ta,k,oa[k],"->",ob[k])
        print("  sample head:",[(t,o["background-color"],o["color"],o["font-size"],o["padding-top"]) for t,o in c if t.startswith("PRE")][:3])
    b.close()
