"""Diff two report JSON files of one copy: use case states, figures, and what else moved."""

from __future__ import annotations

import json
import sys
from pathlib import Path

RETIRED = {"superseded", "deprecated", "archived"}


def load(path: str) -> tuple[dict, dict]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data, {r["id"]: r for r in data["requirements"]}


def md_states(path: str) -> dict[str, str]:
    cells = [line.split("|") for line in Path(path).read_text(encoding="utf-8").splitlines()]
    return {c[3].strip(): c[5].split()[-1] for c in cells if len(c) > 6 and c[2].strip() == "StRS"}


before, b = load(sys.argv[1] + "/r.json")
after, a = load(sys.argv[2] + "/r.json")
md_before, md_after = md_states(sys.argv[1] + "/r.md"), md_states(sys.argv[2] + "/r.md")


def states(records: dict) -> dict[str, str]:
    return {
        i: r["stakeholder_test_coverage"]["status"]
        for i, r in records.items()
        if r.get("stakeholder_test_coverage")
    }


sb, sa = states(b), states(a)
assert sb.keys() == sa.keys()
print("use cases", len(sa))
for label, s in (("base", sb), ("head", sa)):
    print(label, "covered", sum(v == "covered" for v in s.values()),
          "missing", sum(v == "missing" for v in s.values()))
changed = [(i, sb[i], sa[i]) for i in sorted(sa) if sb[i] != sa[i]]
print("JSON state changes:", len(changed))
for item in changed:
    identifier = item[0]
    causes = [
        (c["id"].split("-SwRS-")[-1] if "-SwRS-" in c["id"] else c["id"],
         b[c["id"]]["frontmatter"].get("req_lifecycle"),
         "exempt" if b[c["id"]]["diagnostics"]["exempted"] else "not-exempt",
         "tests=%d" % b[c["id"]]["tests"]["count"])
        for c in b[identifier]["stakeholder_test_coverage"]["linked_swrs"]
        if c["status"] != "covered"
    ]
    print("  ", *item, causes)
md_changed = [(i, md_before.get(i), md_after.get(i))
              for i in sorted(set(md_before) | set(md_after)) if md_before.get(i) != md_after.get(i)]
print("Markdown rows base/head:", len(md_before), len(md_after))
print("Markdown state changes:", md_changed)
print("JSON == Markdown at head:",
      all(md_after[i] == sa[i] for i in md_after), "rows missing from md:", sorted(set(sa) - set(md_after)))
for key in ("totals", "stakeholder_test_coverage"):
    for label, data in (("base", before), ("head", after)):
        print(label, key, {k: v for k, v in data[key].items() if not isinstance(v, list)})
retired = [i for i, r in a.items() if r["frontmatter"].get("req_lifecycle") in RETIRED]
print("retired:", len(retired), [(a[i]["tier"], a[i]["coverage_target"]) for i in retired])
print("retired records kept:", set(retired) <= set(b), "record ids equal:", set(a) == set(b))
differing = sorted({k for i in a for k in a[i] if a[i][k] != b[i][k]})
print("record keys that differ:", differing)
print("top keys that differ:",
      sorted(k for k in after if k not in ("requirements", "generated_at") and after[k] != before.get(k)))
print("format_version", before["format_version"], after["format_version"])
