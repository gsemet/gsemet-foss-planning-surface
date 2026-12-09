"""Independent check of split-misses.md's rows and totals, and of the named cases. argv: CR folder."""
import json, re, sys
from collections import Counter
from pathlib import Path
d = Path(sys.argv[1]) / "work" / "gates"
load = lambda n: json.loads((d / n).read_text(encoding="utf-8"))
measure, changed, red = load("measure.json"), load("forge-files.json"), load("forge-red.json")
SRC = "skills/chantier/scripts/cli/src/chantier/"
AREAS = tuple(SRC + a + "/" for a in ("clients/web", "clients/tui", "board", "hub", "writer"))
text = (d / "split-misses.md").read_text(encoding="utf-8")
rows = [[x.strip() for x in l.strip("|").split("|")] for l in text.splitlines() if l.startswith("| CR-")]
crs = {c["cr"]: c for c in measure["crs"] if c.get("pr")}
def kind(pr):
    p = changed[str(pr)]
    src = [x for x in p if x.startswith(SRC)]
    if not any(x.startswith(AREAS) for x in p): return "touches none"
    return "only" if src and all(x.startswith(AREAS) for x in src) else "both"
# raw reds, read on their own
raw = set()
for r in red:
    m = re.match(r"chantier/batch-(\d+)/cr-(\d+)", r["branch"])
    if not m or not 24 <= int(m[1]) <= 33: continue
    cr = "CR-" + m[2]
    if cr not in crs: continue
    for j in r["said"].get("jobs", {}).values():
        raw |= {(cr, "scenario unit", u, "CI") for u in j["units"]}
        raw |= {(cr, "test file", t.split("::")[0], "CI") for t in j["tests"]}
for c in crs.values():
    for g in c.get("gates", []):
        raw |= {(c["cr"], "test file", t, "local log") for t in g.get("failed", [])}
        if g["ok"] is False and g["kind"] == "long gate":
            raw |= {(c["cr"], "scenario unit", u, "local log") for u, x in (g.get("units") or {}).items() if x.get("status") == "FAIL"}
        if g["ok"] is False and g["kind"] == "eval-dry-run":
            raw.add((c["cr"], "dry run", "eval-dry-run", "local log"))
got = {(r[0], r[2], r[3], r[4]) for r in rows}
print("rows", len(rows), "raw reds", len(raw), "in table not raw:", sorted(got - raw))
print("raw not in table:", sorted(raw - got))
print("wrong kind:", [r[0] for r in rows if r[5] != kind(r[1])])
for col, label in ((6, "26.5"), (7, "11.0")):
    lost = [r for r in rows if r[col] == "LOST"]
    print(label, "lost", len(lost), "CRs", len({r[0] for r in lost}), dict(Counter(r[5] for r in lost)))
    for r in lost: print("   ", r[0], r[2], r[3], r[4], r[5])
    bad = [r for r in rows if r[5] == "both" and r[col] == "LOST"] + [r for r in rows if r[5] == "only" and r[2] != "test file" and r[col] != "LOST"] + [r for r in rows if r[5] == "touches none" and r[2] != "test file" and r[col] == "LOST"]
    print("    rows against the supposition:", bad)
print("CRs with a red", len({r[0] for r in rows}))
print("-- named cases in forge-red.json")
for r in red:
    for jn, j in r["said"].get("jobs", {}).items():
        for t in j["tests"]:
            if any(k in t for k in ("test_serve_webui", "test_live_link", "test_board.py")):
                print(r["branch"][:30], r["event"], jn, t)
