"""Waits over five minutes between two calls of one agent: what ran in them, how the wait was made, what the lost cache cost."""
from datetime import datetime
from lib import *
def T(x): return datetime.fromisoformat(x.replace("Z", "+00:00"))
def label(call):
    out = []
    for t in call["tools"]:
        if t["command"]:
            cmd = t["command"]
            hit = [k for k in ("just check-changed", "just check", "just scenario", "just test", "just ", "pytest", "gate", "run_scenario", "gh pr checks", "gh run watch", "sleep", "until ", "tail -f") if k in cmd]
            out.append((hit[0].strip() if hit else "other shell") + (" [background]" if t["args"].get("run_in_background") else "") + f" timeout={int(t['args'].get('timeout') or 0)//1000}s")
        else: out.append(t["name"])
    return " + ".join(out) or "text only"
data = everything()
for g in sys.argv[1:] or ["batch37"]:
    if not g: continue
    for role in ("coder", "verifier", "inspector", "cr-driver", "stack-driver", "foreman", "spec-writer"):
        rows = Counter(); cost = Counter(); n = lost_calls = 0; per_cr = Counter()
        A = [a for a in data[g] if a["role"] == role]
        for a in A:
            prev = None
            for c in a["calls"]:
                if prev and c["usd"]:
                    gap = (T(c["t"]) - T(prev["t"])).total_seconds() / 60
                    w = sum(c["tokens"][1:3]); lost = min(max(0, min(prev["ctx"], c["ctx"]) - c["tokens"][3]), w)
                    if gap > 5 or lost > 3000:
                        k = (label(prev), "wake" if c["woke"] else "same turn", "5-10 min" if 5 < gap <= 10.9 else "<5 min" if gap <= 5 else ">10 min", "lost" if lost > 3000 else "kept")
                        rows[k] += 1
                        if lost > 3000:
                            d = (c["usd"][1] + c["usd"][2]) * lost / w - lost * costs._price(c["model"], c["ctx"], PRICES)[3] / 1e6
                            cost[k] += d; per_cr[a["what"]] += d
                prev = c
        print(f"## {g} {role}: {len(A)} agents; dollars lost {sum(cost.values()):.2f} over {len({a['what'] for a in A})} CRs; agents hit {len(per_cr)} CRs")
        for k, v in rows.most_common(14): print("  ", v, k, f"${cost[k]:.2f}")
