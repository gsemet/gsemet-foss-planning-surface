"""What else moved between the two Studio reports, and HTML against JSON (no owner data printed)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

base, head = Path(sys.argv[1]), Path(sys.argv[2])
b = json.loads((base / "r.json").read_text(encoding="utf-8"))
a = json.loads((head / "r.json").read_text(encoding="utf-8"))
br = {r["id"]: r for r in b["requirements"]}
ar = {r["id"]: r for r in a["requirements"]}

differ = [i for i in ar if ar[i]["tests"] != br[i]["tests"]]
print("records whose 'tests' block differs:", len(differ))
kinds: dict[tuple, int] = {}
for i in differ:
    keys = tuple(sorted(k for k in set(ar[i]["tests"]) | set(br[i]["tests"])
                        if ar[i]["tests"].get(k) != br[i]["tests"].get(k)))
    detail = tuple((k, str(br[i]["tests"].get(k))[:20], str(ar[i]["tests"].get(k))[:20])
                   for k in keys if k != "files")
    signature = (ar[i]["tier"], ar[i]["frontmatter"].get("req_lifecycle"), keys, detail)
    kinds[signature] = kinds.get(signature, 0) + 1
for signature, count in kinds.items():
    print("  ", count, signature)

flags = [i for i in ar if ar[i]["coverage_target"] != br[i]["coverage_target"]]
print("coverage_target differs:", [(i, ar[i]["frontmatter"].get("req_lifecycle")) for i in flags])
for key in ("legacy", "marker_coverage"):
    for sub in sorted(set(a[key]) | set(b[key])):
        x, y = b[key].get(sub), a[key].get(sub)
        if x != y:
            if isinstance(x, dict):
                print(key, sub, {k: (str(x.get(k))[:60], str(y.get(k))[:60])
                                 for k in set(x) | set(y) if x.get(k) != y.get(k)})
            elif isinstance(x, list):
                print(key, sub, "len", len(x), "->", len(y))
            else:
                print(key, sub, x, "->", y)


def html_states(path: Path, records: dict) -> dict[str, str]:
    single = path.read_text(encoding="utf-8")
    result = {}
    for identifier, record in records.items():
        if not record.get("stakeholder_test_coverage"):
            continue
        row = re.search(rf'<tr id="{re.escape(identifier)}"[^>]*>(.*?)</tr>', single, re.S)
        if row:
            word = re.findall(r'<td class="[^"]*">([^<]*)</td>', row.group(1))[-1]
            result[identifier] = {"yes": "covered", "no": "missing"}.get(word, word)
    return result


for label, folder, records in (("base", base, br), ("head", head, ar)):
    states = html_states(folder / "one.html", records)
    wrong = [(i, records[i]["stakeholder_test_coverage"]["status"], s) for i, s in states.items()
             if records[i]["stakeholder_test_coverage"]["status"] != s]
    print(label, "HTML use case rows:", len(states), "covered",
          sum(s == "covered" for s in states.values()), "(json, html) disagreements:", wrong)
