"""Where the cache writes go: first call, growth of the context, and rewrites (a prefix written again after a miss)."""
import statistics as st
from datetime import datetime
from lib import *
data = everything()
def T(x): return datetime.fromisoformat(x.replace("Z", "+00:00"))
for g in ("run13", "run12", "batch37"):
    print("##", g)
    print("| role | agents | $ first call (read+write) | $ growth writes | rewrites (calls) | tokens rewritten | $ rewrites | gap at rewrite, median min | rewrite calls after a wake |")
    for role in dict.fromkeys(a["role"] for a in data[g]):
        A = [a for a in data[g] if a["role"] == role and a["calls"]]
        first = sum(sum(a["calls"][0]["usd"][:4]) for a in A if a["calls"][0]["usd"])
        grow = rew = 0.0; ev = []; tok = 0
        for a in A:
            prev = None
            for c in a["calls"]:
                if prev is not None and c["usd"]:
                    w = sum(c["tokens"][1:3]); wusd = c["usd"][1] + c["usd"][2]
                    lost = max(0, min(prev["ctx"], c["ctx"]) - c["tokens"][3])  # what the previous call held and this one did not read
                    lost = min(lost, w)
                    if lost > 3000:
                        rew += wusd * lost / w; tok += lost
                        ev.append(((T(c["t"]) - T(prev["t"])).total_seconds() / 60, c["woke"], lost))
                        grow += wusd * (w - lost) / w
                    else: grow += wusd
                prev = c
        print(f"| {role} | {len(A)} | {first:.2f} | {grow:.2f} | {len(ev)} | {tok:,} | {rew:.2f} | {st.median(e[0] for e in ev) if ev else 0:.0f} | {sum(bool(e[1]) for e in ev)} |  gaps: {sorted(round(e[0]) for e in ev)[:60]}")
