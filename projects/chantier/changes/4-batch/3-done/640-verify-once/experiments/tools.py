import json, re, collections
s=json.load(open("sessions.json"))
want={"coder","verifier","inspector","investigator","conflict-resolver"}
agg=collections.defaultdict(collections.Counter); cnt=collections.defaultdict(collections.Counter)
def key(name, inp):
    if name in ("Bash","PowerShell"):
        c=(inp.get("command") or "").strip()
        c=re.sub(r"^(cd [^&;]+(&&|;)\s*)","",c)
        m=re.search(r"(just [\w-]+|uv run [^ ]+ [^ ]+|chantier\.py \S+(?: \S+)?|git \w+|gh \w+ \w+|pytest|python \S+|grep|rg|cat|sed|ls|find|head|tail)",c)
        return name+":"+(m.group(1) if m else c[:25])
    if name=="Read": return "Read"
    return name
for r,f,c in s:
    if r not in want: continue
    pend={}
    for line in open(f,encoding="utf-8",errors="replace"):
        try:d=json.loads(line)
        except: continue
        m=d.get("message",{}); cont=m.get("content")
        if not isinstance(cont,list): continue
        for b in cont:
            if not isinstance(b,dict): continue
            if b.get("type")=="tool_use": pend[b["id"]]=key(b["name"],b.get("input") or {})
            elif b.get("type")=="tool_result":
                k=pend.get(b.get("tool_use_id"),"?"); t=b.get("content")
                n=len(json.dumps(t)) if not isinstance(t,str) else len(t)
                agg[r][k]+=n; cnt[r][k]+=1
for r in agg:
    tot=sum(agg[r].values())
    print(f"\n== {r}: tool output {tot/1e6:.1f} M chars (~{tot/4e6:.1f} M tokens)")
    for k,v in agg[r].most_common(12): print(f"   {k:45} {v/1e3:8.0f}k chars  {cnt[r][k]:5} calls  avg {v//cnt[r][k]}")
