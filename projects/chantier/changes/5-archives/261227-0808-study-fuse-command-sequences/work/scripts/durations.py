"""How long a spec-writer, a worker and a Driver last, and the shells they use."""
import statistics as st
from lib import *
from levers import T
for g, ag in everything().items():
    if g not in ("run13", "batch37"): continue
    for role in dict.fromkeys(a["role"] for a in ag):
        A = [a for a in ag if a["role"] == role]
        d = [(T(a["calls"][-1]["t"]) - T(a["calls"][0]["t"])).total_seconds() / 60 for a in A]
        sh = Counter(t["name"] for a in A for c in a["calls"] for t in c["tools"] if t["name"] in b.SHELLS)
        print(g, role, len(A), f"minutes median {st.median(d):.0f}, max {max(d):.0f}", dict(sh))
