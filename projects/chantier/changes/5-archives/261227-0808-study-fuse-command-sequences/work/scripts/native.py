"""Native subagent Drivers against T3 Code thread Drivers: the same role in the same project, whole life, from the recorded sessions."""
import pickle, statistics as st
from datetime import datetime
from lib import *
def T(x): return datetime.fromisoformat(x.replace("Z", "+00:00"))
def project(folder):
    """chantier, its evals (by run), or another project of the user, numbered."""
    if folder == REAL or folder.startswith(REAL + "--claude"): return "chantier"
    if folder.startswith(REAL + "-eval"): return "eval " + folder[len(REAL) + 6:]
    return "other project " + str(OTHERS.setdefault(folder, len(OTHERS) + 1))
OTHERS = {}
rows = pickle.load(open(sys.argv[1], "rb"))
groups = defaultdict(list)
for r in rows:
    if r["role"] not in ("cr-driver", "stack-driver"): continue
    v = tuple(map(int, r["version"].split(".")))
    if v < (2, 1, 321): continue
    a = read([Path(r["path"])], r["role"], "", r["folder"])
    if len(a["calls"]) < 8 or any(c["usd"] is None for c in a["calls"]): continue
    rew = tok = n = 0; prev = None; w5 = w1 = 0
    for c in a["calls"]:
        w = sum(c["tokens"][1:3]); w5 += c["tokens"][1]; w1 += c["tokens"][2]
        if prev:
            lost = min(max(0, min(prev["ctx"], c["ctx"]) - c["tokens"][3]), w)
            if lost > 3000: rew += (c["usd"][1] + c["usd"][2]) * lost / w; tok += lost; n += 1
        prev = c
    groups[(r["role"], "thread" if r["main"] else "native", project(r["folder"]), a["calls"][0]["model"])].append(
        dict(first=a["calls"][0]["ctx"], calls=len(a["calls"]), usd=usd(a["calls"]), read=usd(a["calls"], 3), write=usd(a["calls"], 1) + usd(a["calls"], 2), out=usd(a["calls"], 4), rew=rew, n=n, w5=w5, w1=w1, rr=sum(c["tokens"][3] for c in a["calls"]) / len(a["calls"])))
print("| role | kind | project | model | sessions | first call med | calls med | re-read per call | $ med | $ mean | read | write | output | rewrites per session | $ rewrites mean | 1h share of writes |")
for k, v in sorted(groups.items()):
    if len(v) < 3: continue
    m = lambda f: st.mean(x[f] for x in v); md = lambda f: st.median(x[f] for x in v)
    print(f"| {' | '.join(k)} | {len(v)} | {md('first'):,.0f} | {md('calls'):.0f} | {m('rr'):,.0f} | {md('usd'):.2f} | {m('usd'):.2f} | {m('read'):.2f} | {m('write'):.2f} | {m('out'):.2f} | {m('n'):.1f} | {m('rew'):.2f} | {m('w1')/max(1,m('w1')+m('w5')):.0%} |")
