from common import *
S="http://127.0.0.1:18652/"
SEL="pre, pre:not(.mermaid) code, :not(pre) > code, blockquote"
KEEP=("font-size","line-height","padding-top","padding-right","padding-bottom","padding-left","margin-top","margin-right","margin-bottom","margin-left","background-color","color","font-family","border-top-width","border-top-color","border-top-style","border-top-left-radius","white-space-collapse","text-wrap-mode","overflow-x","font-weight","font-style")
def pick(items): return [(t,{k:o[k] for k in KEEP}) for t,o in items if not t.startswith("path") and not t.startswith("rect")]
with sync_playwright() as p:
    b=browser(p)
    for pgname in ("index.html","Core/StRS-CORE-001/index.html"):
      for vw in (1280,500):
        res={}
        for name,u in (("base",f"basesite/{pgname}"),("chunk",f"chunkhost/{pgname}")):
            pg=b.new_context(viewport={"width":vw,"height":900}).new_page(); pg.goto(S+u); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1200)
            sel=SEL if name=="chunk" else SEL
            if name=="base": sel=SEL
            items=snap(pg,"body "+SEL.replace(", ",", body ") if False else SEL) if name=="chunk" else snap(pg,"body, "+SEL)
            res[name]=pick(items)
            if name=="chunk" and vw==1280: res["pre"]=[(t,o) for t,o in res[name] if t.startswith("PRE") or t.startswith("CODE")]
        a=[x for x in res["base"] if not x[0].startswith("BODY")]; c=[x for x in res["chunk"] if not x[0].startswith("DIV.okfreq-report")]
        n=0; seen=set()
        # base page also contains non-report elements (site chrome?) so compare only elements by position among tags
        print(pgname,vw,"base els",len(a),"chunk els",len(c))
        for (ta,oa),(tb,ob) in zip(a,c):
            for k in oa:
                if oa[k]!=ob[k] and (ta,k,oa[k],ob[k]) not in seen:
                    seen.add((ta,k,oa[k],ob[k])); n+=1; print("  ",ta,tb,k,oa[k],"->",ob[k])
        print("  diffs",n)
        pr=[(t,{k:o[k] for k in ("font-size","line-height","padding-top","padding-left","margin-top","background-color")}) for t,o in res["chunk"] if t.startswith(("PRE","CODE.")) or t=="CODE."]
        if vw==1280: print("  chunk PRE/CODE sample:",[x for x in res["chunk"] if x[0].startswith("PRE")][:2] and [(t,{k:o[k] for k in ("font-size","line-height","padding-top","padding-left","margin-top","background-color")}) for t,o in res["chunk"] if t.startswith("PRE")][:3])
    b.close()
