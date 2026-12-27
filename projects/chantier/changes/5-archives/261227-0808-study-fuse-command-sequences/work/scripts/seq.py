"""One line per model call of an agent: what it held, its output tokens, its context. No text, no argument."""
from lib import *
from q3 import key, REAL_OTHER
def tag(c):
    out = []
    for t in c["tools"]:
        if t["chantier"]: out += [key(x["words"], x["plain"]) for x in t["chantier"]]
        o = REAL_OTHER(t["other"])
        if t["command"] is not None and o: out += ["$" + x for x in dict.fromkeys(o)]
        elif t["command"] is not None and not t["chantier"]: out.append("$" + "/".join(dict.fromkeys(t["other"])))
        if t["command"] is None:
            out.append(t["name"].replace("mcp__t3-code__", "t3:") + (":" + str(t["args"].get("subagent_type", "")).replace("chantier:", "") if t["name"] == "Agent" else ""))
    return out
if __name__ == "__main__":
    g, role, k = sys.argv[1], sys.argv[2], int(sys.argv[3] or 0)
    data = {g: [a for a in load(RUNS[g], g) if a["role"]]} if g in RUNS else {g: real()}
    A = [a for a in data[g] if a["role"] == role][k]
    print(g, role, A["what"], len(A["calls"]), "calls")
    for i, c in enumerate(A["calls"], 1):
        err = [t for t in c["tools"] if t["err"]]
        print(f"{i:3} {'WAKE ' if c['woke'] else ''}{c['ctx']:>7,} out {c['tokens'][4]:>5} think {c['think']} text {c['text']:>4} | {' ; '.join(tag(c)) or '(text)'}{'  ERR' if err else ''}")
