import json, re, sys, statistics, datetime as dt
from pathlib import Path
changes, cr = Path(sys.argv[1]), Path(sys.argv[2])
rep = (cr / "experiments/01-timeline.md").read_text(encoding="utf-8")
sections = {}
for m in re.finditer(r"(?ms)^### batch-(\d+) (CR-\d+), PR (\S+)\n(.*?)(?=^### |\Z)", rep):
    sections[m[2]] = (int(m[1]), m[3], m[4])
prs = json.loads((cr / "work/gates/forge-prs.json").read_text(encoding="utf-8"))
for n in (32, 33):
    rec = json.loads((changes / f"5-archives/batches/batch-{n}.json").read_text(encoding="utf-8"))
    from collections import Counter
    print("batch", n, "keys", sorted(rec["crs"][0]))
    print(" results", Counter((c["result"], bool(c.get("pr")), c.get("kind")) for c in rec["crs"]))
    for c in rec["crs"]:
        if c.get("pr") and c["cr"] not in sections:
            print(" PR but no section:", c["cr"], c["result"])
        if c["result"] != "merged":
            print(" non-merged:", c["cr"], c["result"], c.get("pr"))
    fp = {p["number"]: p["headRefName"] for p in prs if p["headRefName"].startswith(f"chantier/batch-{n}/")}
    known = {int(c["pr"].rsplit("/", 1)[1]) for c in rec["crs"] if c.get("pr")}
    print(" forge PRs on batch branches:", len(fp), "not in record:", {k: v for k, v in fp.items() if k not in known})
print("sections", len(sections))
norows, nosrc, srcs, waits = [], [], {}, []
for k, (n, pr, body) in sections.items():
    rows = [l for l in body.split("\n") if l.startswith("| ") and not l.startswith("| step") and not l.startswith("| ---")]
    if not rows:
        norows.append((n, k, pr, body.strip()))
        continue
    if "| step | start | end | min | source |" not in body:
        nosrc.append(k)
    for l in rows:
        cells = [x.strip() for x in l.strip("|").split("|")]
        assert len(cells) == 5, l
        if not cells[4]:
            nosrc.append((k, l))
        srcs[cells[4]] = srcs.get(cells[4], 0) + 1
print("no rows:", norows)
print("rows without source:", nosrc)
print("sources:", srcs)
# medians from the per-CR headers
tot = {}
for k, (n, pr, body) in sections.items():
    m = re.search(r"\*\*(\d+) min\*\*", body)
    if m and pr != "-" and k != "CR-524":
        go = re.search(r"Go (\d\d-\d\d \d\d:\d\d).*?ready (\d\d-\d\d \d\d:\d\d)", body)
        a, b = (dt.datetime.strptime("2026-" + g, "%Y-%m-%d %H:%M") for g in go.groups())
        tot[k] = (n, (b - a).total_seconds() / 60, int(m[1]))
        assert abs(tot[k][1] - tot[k][2]) <= 1.5, (k, tot[k])
for sel in ([32], [33], [32, 33]):
    v = [t[2] for t in tot.values() if t[0] in sel]
    print("median from headers", sel, statistics.median(v), min(v), max(v), len(v))
data = json.loads((cr / "work/gates/measure.json").read_text(encoding="utf-8"))
t = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
for sel in ([32], [33], [32, 33]):
    v = [(t(c["ready"]) - t(c["go"])).total_seconds() / 60 for c in data["crs"] if c["batch"] in sel and c.get("pr") and c.get("kind") != "release" and "ready" in c]
    print("median from measure.json go/ready", sel, round(statistics.median(v), 1), len(v))
    g = [c for c in data["crs"] if c["batch"] in sel and c.get("pr") and c.get("kind") != "release"]
    rec = []
    for n in sel:
        rec += [e for e in json.loads((changes / f"5-archives/batches/batch-{n}.json").read_text(encoding="utf-8"))["crs"] if e.get("pr") and e.get("kind") != "release" and e["result"] == "merged"]
    rounds = sum(e["rounds"] or 0 for e in rec)
    nv = 0; vf = 0
    for e in rec:
        st = json.loads((changes / e["archive"] / "STATUS.json").read_text(encoding="utf-8"))
        nv += sum(s.get("name") == "Verdict" and s.get("verdict") != "VERIFIED" for s in st["steps"])
    print(" guards", sel, "CRs", len(rec), "rounds", rounds, "mean", round(rounds / len(rec), 2), "NOT VERIFIED", nv)
# per-CR guards
print("per-CR NOT VERIFIED in a header:", "NOT VERIFIED" in "".join(b.split("\n")[1] for _, _, b in sections.values()))
