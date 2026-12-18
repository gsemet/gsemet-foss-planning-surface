from common import *
S="http://127.0.0.1:18652/"
pages=["index.html","Core/index.html","Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html","Core/SwRS-CORE-002/index.html"]
with sync_playwright() as p:
    b=browser(p)
    for vw in (1280,500):
      for hist in ("0","1"):
        for pgname in pages:
            res={}
            for site in ("basesite","site"):
                ctx=b.new_context(viewport={"width":vw,"height":900}); pg=ctx.new_page(); errs=[]
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.on("console", lambda m: errs.append(m.text) if m.type=="error" and "favicon" not in m.text and "404" not in m.text else None)
                pg.goto(f"{S}{site}/{pgname}")
                pg.evaluate(f"localStorage.setItem('okfreq-history','{hist}')"); pg.reload(); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
                res[site]=(snap(pg,"html, html *"), pg.inner_text("body"), errs)
                if hist=="0" and pgname=="Core/StRS-CORE-001/index.html": pg.screenshot(path=f"evidence/site-{site}-{vw}.png", full_page=True)
                ctx.close()
            a,bb=res["basesite"],res["site"]
            d=diff(a[0],bb[0])
            print(vw,"hist",hist,pgname,"elements",len(a[0]),len(bb[0]),"style diffs",len(d),"text same",a[1]==bb[1],"errs",a[2],bb[2], d[:3])
    b.close()
