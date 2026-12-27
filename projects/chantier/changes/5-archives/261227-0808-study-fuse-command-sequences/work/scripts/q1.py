"""Question 1: calls, first call, tokens re-read, the first call's share, dollars by kind; run 13 and batch-37, per role."""
import statistics as st, pickle
from lib import *
data = everything()
for g, agents in data.items():
    if g not in ("run13", "batch37", *sys.argv[1:2]): continue
    print("##", g, "models", dict(Counter(c["model"] for a in agents for c in a["calls"])), "cli versions", dict(sum((a["versions"] for a in agents), Counter())))
    print("| role | agents | CRs | calls | calls/agent | first call med (min-max) | read part | written part | second call med | reread/call | F*n share | exact prefix share | peak ctx med | $ total | $ write | $ read | $ output | $/agent | compactions |")
    for role in dict.fromkeys(a["role"] for a in sorted(agents, key=lambda a: (a["role"] not in ("foreman", "cr-driver", "stack-driver"), a["role"]))):
        A = [a for a in agents if a["role"] == role and a["calls"]]
        n = sum(len(a["calls"]) for a in A)
        F = [a["calls"][0]["ctx"] for a in A]
        R = sum(c["tokens"][3] for a in A for c in a["calls"])
        fn = sum(a["calls"][0]["ctx"] * len(a["calls"]) for a in A)
        ex = sum(min(a["calls"][0]["ctx"], c["tokens"][3]) for a in A for c in a["calls"])
        second = [a["calls"][1]["ctx"] for a in A if len(a["calls"]) > 1]
        k = [sum(usd(a["calls"], i) for a in A) for i in range(5)]
        tot = sum(k)
        print(f"| {role} | {len(A)} | {len({a['what'] for a in A})} | {n} | {n/len(A):.1f} | {st.median(F):,.0f} ({min(F):,}-{max(F):,}) | {st.median(a['calls'][0]['tokens'][3] for a in A):,.0f} | {st.median(sum(a['calls'][0]['tokens'][1:3]) for a in A):,.0f} | {st.median(second) if second else 0:,.0f} | {R/n:,.0f} | {fn/R if R else 0:.0%} | {ex/R if R else 0:.0%} | {st.median(max(c['ctx'] for c in a['calls']) for a in A):,.0f} | {tot:.2f} | {k[1]+k[2]:.2f} | {k[3]:.2f} | {k[4]:.2f} | {tot/len(A):.3f} | {sum(a['compactions'] for a in A)} |")
    T = [sum(usd(a["calls"], i) for a in agents) for i in range(5)]
    print("total", round(sum(T), 3), "in/w5/w1h/read/out", [round(x, 3) for x in T], "calls", sum(len(a["calls"]) for a in agents), "cache read", sum(c["tokens"][3] for a in agents for c in a["calls"]))
    unp = Counter(c["model"] for a in agents for c in a["calls"] if not c["usd"]); print("unpriced", unp)
