"""Compare the report forms of the mode bundles: check_modes.py BUNDLES OUT."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import jsonschema

bundles, out = Path(sys.argv[1]), Path(sys.argv[2])


def single_state(single: str, identifier: str) -> str | None:
    found = re.search(rf'<tr id="{identifier}"[^>]*>(.*?)</tr>', single, re.S)
    if found is None:
        return None
    word = re.findall(r'<td class="[^"]*">([^<]*)</td>', found.group(1))[-1]
    return {"yes": "covered", "no": "missing"}.get(word, word)


for mode in ("linked", "validation", "acceptance"):
    ids = json.loads((bundles / mode / "ids.json").read_text(encoding="utf-8"))
    name = {v: k for k, v in ids.items()}
    for moment in ("before", "after"):
        dist = out / mode / moment
        data = json.loads((dist / "r.json").read_text(encoding="utf-8"))
        schema = json.loads((dist / "r.schema.json").read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema).validate(data)
        records = {r["id"]: r for r in data["requirements"]}
        md = (dist / "r.md").read_text(encoding="utf-8")
        rows = [line.split("|") for line in md.splitlines()]
        md_states = {name[c[3].strip()]: c[5].split()[-1] for c in rows
                     if len(c) > 6 and c[2].strip() == "StRS"}
        single = (dist / "one.html").read_text(encoding="utf-8")
        json_states, html_states = {}, {}
        for key in "ABCDEF":
            json_states[key] = records[ids[key]]["stakeholder_test_coverage"]["status"]
            html_states[key] = single_state(single, ids[key])
        manifest = json.loads((dist / "chunks" / "manifest.json").read_text(encoding="utf-8"))
        totals, markers = data["totals"], data["marker_coverage"]
        strs = data["stakeholder_test_coverage"]
        print(f"== {mode} {moment}: format_version {data['format_version']}, schema valid")
        print("   JSON ", json_states)
        print("   MD   ", md_states)
        print("   HTML ", html_states)
        active = [k for k in "ABCDEF" if records[ids[k]]["frontmatter"]["req_lifecycle"] == "draft"]
        same = all(json_states[k] == md_states.get(k) == html_states.get(k) for k in active)
        print("   same in the three for use cases in force", active, "->", same)
        print("   totals", [totals[k] for k in ("requirements", "coverage_target_requirements",
                                                  "implemented", "tested")],
              "combined", totals["combined_coverage_percent"])
        print("   strs", {k: strs[k] for k in ("requirements", "covered") if k in strs},
              strs.get("paths", ""))
        print("   manifest strs", manifest["figures"]["stakeholder_test_coverage"])
        print("   scopes", {k: v.get("requirements", v.get("coverage_target_requirements"))
                             for k, v in data["scopes"].items()})
        print("   missing impl", sorted(name[i] for i in markers["missing_implementation"]))
        print("   missing tests", sorted(name[i] for i in markers["missing_tests"]))
        print("   exemptions", sorted(name[e["id"]] for e in markers["exemptions"]))
        for key in ("A", "B", "D", "E"):
            linked = records[ids[key]]["stakeholder_test_coverage"]["linked_swrs"]
            print(f"   linked {key}", {name[c["id"]]: c["status"] for c in linked})
        retired = {k: r for k, r in ((name[i], r) for i, r in records.items())
                   if r["frontmatter"]["req_lifecycle"] != "draft"}
        if retired:
            print("   retired records", {k: (r["frontmatter"]["req_lifecycle"],
                                             r.get("coverage_target"),
                                             len(r["tests"]["files"]),
                                             len(r["derives_from"])) for k, r in sorted(retired.items())})
        print("   population:", data["coverage_definition"]["population"])
