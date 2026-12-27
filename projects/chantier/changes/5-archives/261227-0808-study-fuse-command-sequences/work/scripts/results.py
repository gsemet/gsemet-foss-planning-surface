"""What fills the context after the first call: characters of tool results by source, and the project's instruction file read again."""
import statistics as st
from lib import *
from q3 import key
data = everything()
for g in ("run13", "batch37"):
    for role in ("cr-driver", "stack-driver", "foreman", "coder", "verifier", "inspector"):
        A = [a for a in data[g] if a["role"] == role]
        src = Counter(); cnt = Counter(); again = Counter(); chars = Counter(); out = Counter()
        for a in A:
            for c in a["calls"]:
                for t in c["tools"]:
                    ks = sorted({key(x["words"], x["plain"]) for x in t["chantier"]})
                    k = ("chantier: " + "+".join(ks)) if ks else t["name"] if t["command"] is None else "shell: " + (t["other"][0] if t["other"] else "?")
                    src[k] += t["len"]; cnt[k] += 1
                    out[t["name"] if t["command"] is None else "shell"] += len(json.dumps(t["args"], ensure_ascii=False))
                    path = str(t["args"].get("file_path") or "") + " " + (t["command"] or "")
                    if re.search(r"AGENTS\.md", path) and t["len"] > 6000: again["AGENTS.md"] += 1; chars["AGENTS.md"] += t["len"]
                    if "rules" in ks: again["rules"] += 1; chars["rules (whole result)"] += t["len"]
        tot = sum(src.values())
        print(f"## {g} {role}: {len(A)} agents, tool results {tot/len(A):,.0f} chars per agent, tool inputs {sum(out.values())/len(A):,.0f} chars per agent {[(k, round(v/len(A))) for k, v in out.most_common(4)]}")
        for k, v in src.most_common(12): print(f"   {v/len(A):>8,.0f} chars per agent, {cnt[k]/len(A):.1f} calls | {k}")
        print("   read again:", dict(again), {k: round(v / max(1, again[k.split(' ')[0]])) for k, v in chars.items()})
