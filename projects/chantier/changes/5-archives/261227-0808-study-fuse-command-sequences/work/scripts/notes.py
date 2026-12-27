"""Question 3: what the Drivers' notes and phases say, by the kind the card asks for, and the command run beside them."""
from lib import *
from q3 import key
KINDS = [("approved at <head> (card)", r"approved at|approve"), ("approved, committed as <sha> (card)", r"committed as"), ("before first push: <check>: pass (card)", r"before (the )?first push|^checks? before|pre-push|fast gate"),
         ("closing: <step> (card)", r"^closing"), ("matrix probe (card)", r"matrix probe"), ("anomaly or refused (card)", r"^(anomaly|refused)"), ("rebase or move", r"rebas|move |moved"), ("CI", r"\bCI\b|checks? (green|pass)"), ("PR opened", r"\bPR\b|pull request")]
def kind(text):
    low = text.lower().strip()
    if re.search("committed as", low): return KINDS[1][0]
    for name, rx in KINDS:
        if re.search(rx, text.strip(), re.I): return name
    return "other, the agent's own"
data = everything()
for g in ("run13", "run12", "batch37"):
    A = [a for a in data[g] if a["role"] == "cr-driver"]; n = Counter(); beside = defaultdict(Counter); ph = Counter(); phb = defaultdict(Counter); own = 0
    for a in A:
        for c in a["calls"]:
            ks = [key(x["words"], x["plain"]) for t in c["tools"] for x in t["chantier"]]
            for t in c["tools"]:
                for x in t["chantier"]:
                    w = x["words"]
                    if not w or w[0] not in ("note", "phase"): continue
                    others = [k for k in ks if k not in ("note", "phase", "help", "next", "status", "rules", "host", "log")]
                    if w[0] == "note":
                        k = kind(" ".join(w[2:])); n[k] += 1; beside[k][others[0] if others else ("git/gh/tool" if len(c["tools"]) > 1 or t["other"] else "nothing else")] += 1
                    else:
                        p = w[2] if len(w) > 2 else "?"; p = p if re.fullmatch(r"[a-z-]+", p) else "?"
                        note = "--note" in x["plain"]; ph[(p, note)] += 1; phb[p][others[0] if others else "-"] += 1
    print(f"## {g}: {len(A)} Drivers, notes {sum(n.values())}, phases {sum(ph.values())} ({sum(v for (p, q), v in ph.items() if q)} with --note)")
    for k, v in n.most_common(): print(f"   note | {k} | {v} | beside {dict(beside[k].most_common(4))}")
    for p in dict.fromkeys(p for (p, _), _ in ph.most_common()): print(f"   phase | {p} | {ph[(p, True)] + ph[(p, False)]} | with --note {ph[(p, True)]} | beside {dict(phb[p].most_common(4))}")
