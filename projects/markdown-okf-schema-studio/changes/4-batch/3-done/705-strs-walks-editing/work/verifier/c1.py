import json, sys, re, pathlib, yaml
def count(root, trace):
    t = json.load(open(trace, encoding="utf-8-sig"))
    paths = []
    for f in pathlib.Path(root, "requirements/tiers/strs").rglob("StRS-*.md"):
        fm = yaml.safe_load(f.read_text(encoding="utf-8").split("\n---", 1)[0][4:])
        if fm.get("req_lifecycle") in ("superseded", "retired"): continue
        for s in fm.get("scenarios") or []:
            paths.append((fm["id"], s["id"], fm["scope"], bool(fm.get("acceptance_exemption"))))
    m = {}
    for e in t["scenario_markers"]:
        m.setdefault((e["marker"], e["id"], e["fragment"]), []).append(e["file"].replace("\\", "/"))
    kinds = sorted({k[0] for k in m})
    tested = lambda p: any(not x.startswith("test/integration/") for x in m.get(("tests", p[0], p[1]), []))
    accepted = lambda p: bool(m.get(("accepts", p[0], p[1])))
    for label, sel in (("editing", [p for p in paths if p[2] == "editing"]), ("all scopes", paths)):
        print(f"  {label}: use cases {len({p[0] for p in sel})}, paths {len(sel)}, Tested by {sum(map(tested, sel))}, Accepted by {sum(map(accepted, sel))}, without Tested by {sum(not tested(p) for p in sel)}, without Accepted by {sum(not accepted(p) for p in sel)}, waivers {sum(p[3] for p in sel)}")
    print("  marker kinds:", kinds)
    return paths, m
for name, root, trace in (("base 1b846272", sys.argv[1], sys.argv[2]), ("head 8b1b9ce", sys.argv[3], sys.argv[4])):
    print(name); count(root, trace)
