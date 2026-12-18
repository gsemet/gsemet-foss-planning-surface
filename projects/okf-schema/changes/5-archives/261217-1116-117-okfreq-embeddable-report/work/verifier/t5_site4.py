from common import *
S="http://127.0.0.1:18652/"
GEOM={"height","width","block-size","inline-size","perspective-origin","transform-origin"}
def nocp(items): return [(t,{k:v for k,v in o.items() if not k.startswith('--')}) for t,o in items]
with sync_playwright() as p:
    b=browser(p)
    for pgname in ("index.html","Core/StRS-CORE-001/index.html"):
        res={}
        for site in ("basesite","site"):
            pg=b.new_context(viewport={"width":1280,"height":900}).new_page(); pg.goto(f"{S}{site}/{pgname}"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
            items=snap(pg,"html, html *")
            if site=="site":
                items=[x for x in items if not x[0].startswith("DIV.okfreq-report")]
                idx=[k for k,x in enumerate(items) if x[0]=="LINK."]; items.pop(idx[-1])
            res[site]=nocp(items)
        seen=set()
        for (ta,oa),(tb,ob) in zip(res["basesite"],res["site"]):
            for k in oa:
                if k in GEOM: continue
                if oa[k]!=ob.get(k):
                    key=(ta,k,oa[k],ob.get(k))
                    if key in seen: continue
                    seen.add(key); print(pgname,"|",ta,"|",k,"|",oa[k][:50],"->",str(ob.get(k))[:50])
    b.close()
