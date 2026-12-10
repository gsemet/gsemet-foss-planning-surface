"""Independent read of both ends of each counted CR: go and hand-back from its STATUS steps,
green CI at its head from the cached forge runs. Args: <CR folder> <changes folder>."""
import json, sys, statistics, datetime as dt
from pathlib import Path
cr, changes = map(Path, sys.argv[1:3])
t = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
m = {(c["batch"], c["cr"]): c for c in json.loads((cr / "work/gates/measure.json").read_text(encoding="utf-8"))["crs"]}
runs = json.loads((cr / "work/gates/forge-runs.json").read_text(encoding="utf-8"))
tot, bad = {32: [], 33: []}, []
for n in (32, 33):
    for e in json.loads((changes / f"5-archives/batches/batch-{n}.json").read_text(encoding="utf-8"))["crs"]:
        if e["result"] != "merged" or e.get("kind") == "release" or not e.get("pr"):
            continue
        steps = json.loads((changes / e["archive"] / "STATUS.json").read_text(encoding="utf-8"))["steps"]
        at = sorted(t(s["at"]) for s in steps if s.get("at"))
        hand = sorted(t(s["at"]) for s in steps if s.get("name") == "Handed back")
        if not hand:
            continue
        c = m[(n, e["cr"])]
        green = [t(r["updatedAt"]) for r in runs if c["head"] and r["headSha"].startswith(c["head"]) and r["event"] == "pull_request" and r["conclusion"] == "success"]
        ready = max(hand[0], min(green)) if green else hand[0]
        if abs((at[0] - t(c["go"])).total_seconds()) > 1 or abs((ready - t(c["ready"])).total_seconds()) > 1:
            bad.append(e["cr"])
        tot[n].append((ready - at[0]).total_seconds() / 60)
print("CRs whose ends differ from measure.json:", bad)
for k, v in (("32", tot[32]), ("33", tot[33]), ("32+33", tot[32] + tot[33])):
    print(k, len(v), round(statistics.median(v), 1), round(min(v), 1), round(max(v), 1))
