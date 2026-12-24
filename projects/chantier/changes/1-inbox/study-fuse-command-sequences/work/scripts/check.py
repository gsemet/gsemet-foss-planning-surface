"""Checks the reader against the saved scorecards of runs 9 to 13: per role, agents, calls, commands, cache read, dollars."""
import json
from lib import *
for run, folder in RUNS.items():
    agents = [a for a in load(folder, run) if a["role"]]
    base = {"run9": "2026-12-04-run9", "run10": "2026-12-04-run10", "run11": "2026-12-09-run11", "run12": "2026-12-12-run12", "run13": "2026-12-17-run13"}[run]
    score = json.loads((KIT.parent / "results" / f"cost-real-foreman-{base}.json").read_text(encoding="utf-8"))["figures"]["roles"]
    print("##", run)
    for role in score:
        g = [a for a in agents if a["role"] == role]; s = score[role]
        mine = (len(g), sum(len(a["calls"]) for a in g), sum(len(t["chantier"]) for a in g for c in a["calls"] for t in c["tools"]),
                sum(c["tokens"][3] for a in g for c in a["calls"]), round(sum(usd(a["calls"]) for a in g), 4))
        want = (s["agents"], s["calls"], s["chantier_commands"], s["cache_read_tokens"], s["usd"])
        print(f"{role:18} mine {mine}  scorecard {want}  {'SAME' if mine == want else 'DIFF'}")
    print("   extra roles:", Counter(a["role"] for a in agents if a["role"] not in score))
