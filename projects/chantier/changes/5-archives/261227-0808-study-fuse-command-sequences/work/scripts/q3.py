"""Question 3: each chantier command per role: count, shared model call, alone in its call."""
from lib import *
SUB = {"foreman", "order", "agents", "issues", "models", "board", "seat"}
def key(words, plain):
    if not words: return "--help/none" if "--help" in plain else "(options only)"
    k = words[0]
    if k in SUB and len(words) > 1 and re.fullmatch(r"[a-z][a-z-]*", words[1]): k += " " + words[1]
    if "--help" in plain and k != "help": k += " --help"
    return k
REAL_OTHER = lambda o: [x for x in o if x not in TRIVIAL]
if __name__ == "__main__":
    data = everything()
    for g in [x for x in sys.argv[1:] if x] or ["run13", "batch37"]:
        for role in ("cr-driver", "stack-driver", "foreman"):
            A = [a for a in data[g] if a["role"] == role]
            n = Counter(); shared = Counter(); other = Counter(); alone = Counter(); crs = max(1, len({a["what"] for a in A}))
            sole_kind = Counter(); per_call = Counter(); mc = 0
            for a in A:
                for c in a["calls"]:
                    cmds = [key(x["words"], x["plain"]) for t in c["tools"] for x in t["chantier"]]
                    if not cmds: continue
                    mc += 1; per_call[min(len(cmds), 6)] += 1
                    rest = [t["name"] for t in c["tools"] if not t["chantier"]] + [o for t in c["tools"] for o in REAL_OTHER(t["other"])]
                    for k in cmds:
                        n[k] += 1
                        if len(cmds) > 1: shared[k] += 1
                        elif rest: other[k] += 1
                        else: alone[k] += 1
                    if set(cmds) <= {"note", "phase", "lease"} and not rest: sole_kind["+".join(sorted(set(cmds)))] += 1
            calls = sum(len(a["calls"]) for a in A)
            print(f"## {g} {role}: {len(A)} sessions, {crs} CRs, {calls} model calls, {sum(n.values())} chantier commands in {mc} of them; commands per such call {dict(sorted(per_call.items()))}")
            print("| command | count | per session | with other chantier commands | with git, gh or a tool | alone |")
            for k, v in n.most_common(): print(f"| `{k}` | {v} | {v/len(A):.1f} | {shared[k]} | {other[k]} | {alone[k]} |")
            print("calls holding only bookkeeping (note, phase, lease):", dict(sole_kind))
