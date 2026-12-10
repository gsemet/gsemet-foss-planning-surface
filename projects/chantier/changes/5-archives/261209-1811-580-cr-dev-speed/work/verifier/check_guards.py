import json, re, sys
from pathlib import Path
changes, cr = Path(sys.argv[1]), Path(sys.argv[2])
data = json.loads((cr / "work/gates/measure.json").read_text(encoding="utf-8"))
prs = {p["number"]: p for p in json.loads((cr / "work/gates/forge-prs.json").read_text(encoding="utf-8"))}
for n in (496, 499, 492, 581):
    p = prs.get(n, {}); print(n, p.get("state"), p.get("createdAt"), p.get("mergedAt"), p.get("headRefName", "")[:40])
mine = [c for c in data["crs"] if c["batch"] in (32, 33) and c.get("pr") and c.get("kind") != "release"]
print("no merged_at:", [(c["cr"], c["pr"], prs[c["pr"]]["state"], prs[c["pr"]]["baseRefName"][:50], c.get("result")) for c in mine if not c.get("merged_at")])
rep = (cr / "experiments/01-timeline.md").read_text(encoding="utf-8")
shown = len(re.findall(r"(?m)^\| [^|]*NOT VERIFIED[^|]*\| \d\d-", rep))
print("NOT VERIFIED rows shown in per-CR tables:", shown, "of counted", sum(c.get("not_verified", 0) for c in mine))
for name in ("01-timeline.md","04-program.md","02-gates.md"):
    t=(cr/"experiments"/name).read_text(encoding="utf-8")
    print(name, "mentions measure.json:", t.count("measure.json"))
c = next(c for c in data["crs"] if c["cr"]=="CR-523" and c["batch"]==32)
print({k:v for k,v in c.items() if k not in ("gates",)})
st = json.loads((changes / [e for e in json.loads((changes/"5-archives/batches/batch-32.json").read_text(encoding="utf-8"))["crs"] if e["cr"]=="CR-523"][0]["archive"] / "STATUS.json").read_text(encoding="utf-8"))
for s in st["steps"]:
    print(" ", s.get("at"), s.get("name"), s.get("verdict"))
