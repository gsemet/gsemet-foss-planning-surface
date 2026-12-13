import json, re, glob, os, collections
from datetime import datetime, timezone
base = os.path.expanduser("~/.claude/projects/C--Users-gaeta-Projets-chantier")
T0 = datetime(2026,12,10,10,20,tzinfo=timezone.utc); T1 = datetime(2026,12,12,19,52,tzinfo=timezone.utc)
P = {"claude-opus-5-5": (4,5,8,.2,20),"claude-sonnet-5-5": (2,2.5,4,.1,10),"claude-fable-5-2": (8,10,16,.2,40),"claude-haiku-5-5": (.1,.125,.2,.01,.5)}
def role(first, f):
    m = re.match(r"\s*chantier ([a-z-]+) for", first or "")
    if m: return m.group(1)
    m = re.search(r"chantier ([a-z-]+) for", (first or "")[:2000])
    if m: return m.group(1)+"*"
    if "Foreman" in (first or "")[:3000]: return "foreman"
    return "other"
R=collections.defaultdict(collections.Counter)
gaps=collections.defaultdict(collections.Counter)
for f in glob.glob(base+"/**/*.jsonl", recursive=True):
    if os.path.getmtime(f) < T0.timestamp(): continue
    first=None; prev=None; seen=set(); rows=[]
    for line in open(f, encoding="utf-8", errors="replace"):
        try: d=json.loads(line)
        except: continue
        if first is None and d.get("type")=="user":
            m=d.get("message",{}).get("content")
            if isinstance(m,list): m=" ".join(x.get("text","") for x in m if isinstance(x,dict))
            first=m if isinstance(m,str) else ""
        if d.get("type")!="assistant": continue
        ts=d.get("timestamp"); when=datetime.fromisoformat(ts.replace("Z","+00:00"))
        msg=d.get("message",{}); mid=msg.get("id")
        if mid in seen or not (T0<=when<=T1) or msg.get("model") not in P: continue
        seen.add(mid); rows.append((when,msg))
    if not rows: continue
    r=role(first,f)
    if r=="other": continue
    prevt=None; n=0
    for when,msg in rows:
        u=msg["usage"]; pr=P[msg["model"]]; cc=u.get("cache_creation") or {}
        w5=cc.get("ephemeral_5m_input_tokens",0); w1=cc.get("ephemeral_1h_input_tokens",0)
        if not cc: w5=u.get("cache_creation_input_tokens",0)
        wusd=(w5*pr[1]+w1*pr[2])/1e6; cr=u.get("cache_read_input_tokens",0)
        n+=1
        if n==1: R[r]["$w_start"]+=wusd
        elif (w5+w1)>15000 and (w5+w1)>cr:   # a re-write of most of the context: cache miss
            R[r]["$w_miss"]+=wusd; R[r]["misses"]+=1
            g=(when-prevt).total_seconds()
            b="<5m" if g<300 else "5-60m" if g<3600 else ">1h"
            gaps[r][b]+=1
        else: R[r]["$w_incr"]+=wusd
        R[r]["w5"]+=w5; R[r]["w1"]+=w1
        R[r]["$all"]+=(u.get("input_tokens",0)*pr[0]+cr*pr[3]+u.get("output_tokens",0)*pr[4])/1e6+wusd
        prevt=when
    R[r]["sess"]+=1
for r,c in sorted(R.items(), key=lambda x:-x[1]["$all"]):
    print(f"{r:20} sess {c['sess']:3}  ${c['$all']:7.2f}  write: start ${c['$w_start']:6.2f} miss ${c['$w_miss']:6.2f} ({c['misses']} misses {dict(gaps[r])}) incr ${c['$w_incr']:6.2f}  1h-share {c['w1']/max(1,c['w1']+c['w5']):.0%}")
