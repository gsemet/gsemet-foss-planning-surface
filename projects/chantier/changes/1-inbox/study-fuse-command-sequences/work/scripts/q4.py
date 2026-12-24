"""Question 4: back-to-back chantier-only calls, calls lost to a usage error or a refusal, help calls, starts of a worker."""
import statistics as st
from lib import *
from q3 import key, REAL_OTHER
def keys(c): return [key(x["words"], x["plain"]) for t in c["tools"] for x in t["chantier"]]
def only(c): return bool(c["tools"]) and all(t["chantier"] and not REAL_OTHER(t["other"]) for t in c["tools"])
def failed(t):
    text = (t["result"] or "")[:4000]
    if not t["chantier"]: return None
    if "usage: chantier" in text and b.USAGE_ERROR.search(text): return "usage", b.template(b.USAGE_ERROR.search(text)[0])
    m = b.REFUSAL.search(text)
    return ("refusal", cs.TEMPLATE_ID.sub("<id>", b.template(m[1]))) if m else None
SETUP = {"mcp__t3-code__orchestrator_capabilities", "ToolSearch"}
def main():
    data = everything()
    seqs = defaultdict(Counter); tmpl = defaultdict(Counter)
    print("| group | role | sessions | CRs | calls | chantier-only calls | back to back (B follows A, no wake) | of them with no thinking, no text | $ of those B calls | calls after an error that only retry | usage errors | refusals | calls with help | calls only help | calls only ToolSearch or capabilities |")
    for g, agents in data.items():
        for role in ("cr-driver", "stack-driver", "foreman"):
            A = [a for a in agents if a["role"] == role]
            if not A: continue
            n = co = bb = quiet = retry = ue = rf = h = ho = setup = 0; money = mout = 0.0
            for a in A:
                prev = None
                for c in a["calls"]:
                    n += 1; k = keys(c)
                    co += only(c)
                    if any(x == "help" or x.endswith("--help") for x in k): h += 1; ho += only(c) and all(x == "help" or x.endswith("--help") for x in k)
                    setup += bool(c["tools"]) and all(t["name"] in SETUP for t in c["tools"])
                    fails = [f for t in c["tools"] if (f := failed(t))]
                    ue += sum(f[0] == "usage" for f in fails); rf += sum(f[0] == "refusal" for f in fails)
                    for f in fails: tmpl[f][(g, role)] += 1
                    if prev is not None and not c["woke"] and only(c) and only(prev):
                        bb += 1; q = not c["think"] and not c["text"]; quiet += q
                        money += c["usd"][3] if c["usd"] else 0; mout += c["usd"][4] if c["usd"] else 0
                        seqs[(role, " + ".join(dict.fromkeys(keys(prev))), " + ".join(dict.fromkeys(k)))][g] += 1
                    if prev is not None and not c["woke"] and only(c):
                        pf = [t for t in prev["tools"] if failed(t)]
                        if pf and set(k) & {key(x["words"], x["plain"]) for t in pf for x in t["chantier"]}: retry += 1
                    prev = c
            crs = len({a["what"] for a in A}) if role == "cr-driver" else (5 if g != "batch37" else 16)
            print(f"| {g} | {role} | {len(A)} | {crs} | {n} | {co} | {bb} ({bb/crs:.1f} per CR) | {quiet} | {money:.3f} re-read + {mout:.3f} output | {retry} | {ue} | {rf} | {h} | {ho} | {setup} |")
    print("\nsequences A -> B, all groups, 2 or more")
    for (role, x, y), c in sorted(seqs.items(), key=lambda z: -sum(z[1].values())):
        if sum(c.values()) >= 2: print(sum(c.values()), role, "|", x, "->", y, "|", dict(c))
    print("\nerrors")
    for f, c in sorted(tmpl.items(), key=lambda z: -sum(z[1].values()))[:45]: print(sum(c.values()), f, {f"{g} {r}": v for (g, r), v in c.items()})
main()
