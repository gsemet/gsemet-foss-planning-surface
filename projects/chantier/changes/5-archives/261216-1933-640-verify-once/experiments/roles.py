import json, re, sys, glob, os, collections
from datetime import datetime, timezone
base = os.path.expanduser("~/.claude/projects/C--Users-gaeta-Projets-chantier")
T0 = datetime(2026,12,10,10,20,tzinfo=timezone.utc); T1 = datetime(2026,12,12,19,52,tzinfo=timezone.utc)
P = {"claude-opus-5-5": (4,5,8,.2,20),"claude-sonnet-5-5": (2,2.5,4,.1,10),"claude-fable-5-2": (8,10,16,.2,40),"claude-haiku-5-5": (.1,.125,.2,.01,.5)}
def role_of(text):
    m = re.match(r"\s*chantier ([a-z-]+) for", text or "")
    if m: return m.group(1)
    t = (text or "")[:300].lower()
    if "foreman" in t: return "foreman?"
    return "other"
agg = collections.defaultdict(lambda: collections.Counter())
sess = []
files = glob.glob(base+"/**/*.jsonl", recursive=True)
for f in files:
    if os.path.getmtime(f) < T0.timestamp(): continue
    first=None; c=collections.Counter(); seen=set(); ctxs=[]; tstart=None
    for line in open(f, encoding="utf-8", errors="replace"):
        try: d=json.loads(line)
        except: continue
        ts=d.get("timestamp")
        if not ts: continue
        try: when=datetime.fromisoformat(ts.replace("Z","+00:00"))
        except: continue
        if first is None and d.get("type")=="user":
            m=d.get("message",{}).get("content")
            if isinstance(m,list): m=" ".join(x.get("text","") for x in m if isinstance(x,dict))
            first=m if isinstance(m,str) else ""
        if d.get("type")!="assistant" or not (T0<=when<=T1): continue
        msg=d.get("message",{}); mid=msg.get("id")
        if mid in seen: continue
        seen.add(mid)
        u=msg.get("usage") or {}; model=msg.get("model","")
        if model not in P: continue
        pr=P[model]
        inp=u.get("input_tokens",0); cr=u.get("cache_read_input_tokens",0); out=u.get("output_tokens",0)
        cc=u.get("cache_creation") or {}
        w5=cc.get("ephemeral_5m_input_tokens",0); w1=cc.get("ephemeral_1h_input_tokens",0)
        if not cc: w5=u.get("cache_creation_input_tokens",0)
        c["calls"]+=1; c["in"]+=inp; c["read"]+=cr; c["w5"]+=w5; c["w1"]+=w1; c["out"]+=out
        c["$in"]+=inp*pr[0]/1e6; c["$w"]+=(w5*pr[1]+w1*pr[2])/1e6; c["$read"]+=cr*pr[3]/1e6; c["$out"]+=out*pr[4]/1e6
        ctxs.append(inp+cr+w5+w1)
    if not c["calls"]: continue
    r=role_of(first)
    if "subagents" not in f and r=="other": r="main:"+(first or "")[:40].replace("\n"," ")
    c["sessions"]=1; c["ctxsum"]=sum(ctxs); c["ctxmax"]=max(ctxs); c["first_ctx"]=ctxs[0]
    agg[r]+=c
    sess.append((r,f,c))
tot=collections.Counter()
for r,c in agg.items(): tot+=c
print(f"{'role':38} {'n':>4} {'calls':>6} {'$':>8} {'$read':>7} {'$write':>7} {'$out':>7} {'avgctx':>7} {'firstctx':>8}")
for r,c in sorted(agg.items(), key=lambda x:-(x[1]['$in']+x[1]['$w']+x[1]['$read']+x[1]['$out'])):
    usd=c['$in']+c['$w']+c['$read']+c['$out']
    if usd<0.5: continue
    print(f"{r[:38]:38} {c['sessions']:4} {c['calls']:6} {usd:8.2f} {c['$read']:7.2f} {c['$w']:7.2f} {c['$out']:7.2f} {c['ctxsum']//c['calls']:7} {c['first_ctx']//c['sessions']:8}")
usd=tot['$in']+tot['$w']+tot['$read']+tot['$out']
print("TOTAL", tot['calls'], round(usd,2), "read",round(tot['$read'],2),"write",round(tot['$w'],2),"(w5 tok",tot['w5'],"w1 tok",tot['w1'],")","out",round(tot['$out'],2),"in",round(tot['$in'],2))
json.dump([(r,f,dict(c)) for r,f,c in sess], open(os.path.join(os.path.dirname(__file__),"sessions.json"),"w"))
