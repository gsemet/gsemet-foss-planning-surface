"""Investigator's count of the gaps the CR-715 check would report (read only).

Usage: python count_gaps.py <bundle root> <trace.json>
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from ruamel.yaml import YAML

RETIRED = {"deprecated", "superseded"}


def frontmatter(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            return YAML(typ="safe").load("\n".join(lines[1:end])) or {}
    return {}


def waived(data: dict, flag: str, reason: str) -> bool:
    return data.get(flag) is True and bool(str(data.get(reason) or "").strip())


def main() -> None:
    root = Path(sys.argv[1])
    trace = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    markers = collections.defaultdict(set)
    for m in trace["scenario_markers"]:
        markers[(m["marker"], m["id"], str(m["fragment"]))].add(m["file"].replace("\\", "/"))

    reqs = {}
    for path in sorted(root.glob("tiers/*/**/*.md")):
        data = frontmatter(path)
        if data.get("type") in ("StRS", "SwRS"):
            reqs[data["id"]] = (data, path.as_posix())

    totals = collections.Counter()
    no_tested, no_accepted, no_scen, sw_gaps, only_integration = {}, {}, [], {}, []
    for rid, (data, file) in reqs.items():
        if data.get("req_lifecycle") in RETIRED:
            totals["retired " + data["type"]] += 1
            continue
        ids = [str(s["id"]) for s in data.get("scenarios") or []]
        if data["type"] == "StRS":
            totals["live StRS"] += 1
            totals["paths"] += len(ids)
            if waived(data, "acceptance_exemption", "acceptance_exemption_reason"):
                totals["waived StRS"] += 1
                continue
            if data.get("acceptance_exemption"):
                totals["waiver with blank reason"] += 1
            if not ids:
                no_scen.append(rid)
            t, a = [], []
            for s in ids:
                files = markers.get(("tests", rid, s), set())
                outside = {f for f in files if not f.startswith("test/integration/")}
                if files and not outside:
                    only_integration.append(f"{rid}#{s}")
                if not outside:
                    t.append(s)
                if not markers.get(("accepts", rid, s)):
                    a.append(s)
            if t:
                no_tested[rid] = t
            if a:
                no_accepted[rid] = a
        else:
            totals["live SwRS"] += 1
            totals["SwRS scenarios"] += len(ids)
            exempt = waived(data, "annotation_exemption", "exemption_reason")
            missing = [s for s in ids if not markers.get(("tests", rid, s))]
            if exempt:
                totals["exempt SwRS"] += 1
                totals["exempt scenarios without test"] += len(missing)
                continue
            totals["non-exempt scenarios"] += len(ids)
            if not ids:
                totals["live non-exempt SwRS without scenarios"] += 1
                if not trace["tested"].get(rid):
                    totals["live non-exempt SwRS without scenarios and without test"] += 1
                    print("NOSCEN-NOTEST", rid)
            if missing:
                sw_gaps[rid] = missing

    for key, value in sorted(totals.items()):
        print(f"{key}: {value}")
    print(f"paths with no Tested by: {sum(map(len, no_tested.values()))} in {len(no_tested)} StRS")
    print(f"paths with no Accepted by: {sum(map(len, no_accepted.values()))} in {len(no_accepted)} StRS")
    print(f"paths tested only under test/integration/: {only_integration}")
    print(f"StRS with no scenarios: {len(no_scen)} {no_scen}")
    print(f"SwRS scenarios with no test (not exempt): {sum(map(len, sw_gaps.values()))} in {len(sw_gaps)} SwRS")
    for title, table in (("NOTESTED", no_tested), ("NOACCEPTED", no_accepted), ("NOTEST", sw_gaps)):
        for rid, ids in sorted(table.items()):
            print(f"{title} {reqs[rid][1].split('/requirements/')[-1]}: {rid}: {', '.join(ids)}")


if __name__ == "__main__":
    main()
