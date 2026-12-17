from common import *
S="http://127.0.0.1:18652/"
pages=["index.html","Core/index.html","Core/StRS-CORE-001/index.html","Core/SwRS-CORE-001/index.html","Core/SwRS-CORE-002/index.html"]
def nocp(items): return [(t,{k:v for k,v in o.items() if not k.startswith('--')}) for t,o in items]
def drop(items, site):
    out=[]
    for i,(t,o) in enumerate(items):
        if site=="site" and (t.startswith("DIV.okfreq-report")): continue
        out.append((t,o))
    return out
with sync_playwright() as p:
    b=browser(p); tot=0
    for vw in (1280,500):
      for hist in ("0","1"):
        for pgname in pages:
            res={}
            for site in ("basesite","site"):
                ctx=b.new_context(viewport={"width":vw,"height":900}); pg=ctx.new_page()
                pg.goto(f"{S}{site}/{pgname}"); pg.evaluate(f"localStorage.setItem('okfreq-history','{hist}')"); pg.reload(); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
                items=snap(pg,"html, html *")
                if site=="site":  # drop the extra <link> in head (site.css) as well
                    items=[x for x in items if not x[0].startswith("DIV.okfreq-report")]
                    # first LINK extra: remove one LINK. entry (no class)
                    idx=[k for k,x in enumerate(items) if x[0]=="LINK."]
                    items.pop(idx[-1])
                res[site]=nocp(items); ctx.close()
            a,bb=res["basesite"],res["site"]
            d=diff(a,bb,skip=())
            from collections import Counter
            # ignore ids of mermaid / label differences
            print(vw,"hist",hist,pgname,len(a),len(bb),"style diffs",len(d), Counter(x[1] for x in d).most_common(6), [x for x in d if x[1]!='perspective-origin'][:3])
    b.close()
