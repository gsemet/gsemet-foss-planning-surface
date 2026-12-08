"""The split's precision cost: which red runs a CR would no longer have met. Read-only.

    python 04-split-misses.py --code <code checkout> --data <log folder> --test-log <pytest log>

The supposition is 04-whatif.py's: a CR touching none of the areas that leave (web client,
terminal client, surface server, forge hub, writer) stops running the tests that move; a CR with
source changes in those areas only runs the moved tests alone, and no scenario, dry run or long gate
of this repository; a CR doing both runs everything. The moved tests are the "mostly" set (26.5 %
of the test time) or the "only" set (11.0 %) of 02-analyse.py.

Each red the record holds for a CR of batches 24 to 33 is replayed against that supposition: a red
test file (a CI job's failed test in forge-red.json, or a kept local `just check` log's, as
02-analyse.py reads them), a red scenario unit (a CI `scenario` job in forge-red.json, or a unit
marked FAIL in a kept local long-gate log of measure.json) and a red local dry run. A red is "lost"
when the CR, under the supposition, would no longer run the file, unit or gate that went red.
Writes split-misses.md in the log folder.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ (it holds paths) in the published CR folder
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("analyse", HERE / "02-analyse.py")
analyse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analyse)

SRC = analyse.SRC + "/"
AREAS = tuple(f"{SRC}{k}/" for k in analyse.SPLIT)


def moved_sets(files: dict[str, dict]) -> dict[str, set[str]]:
    """The "mostly" and "only" sets of 02-analyse.py's split_report, by file name."""
    def inside(m: str) -> bool:
        return any(m == d or m.startswith(d + ".") for d in analyse.DOTTED)

    mostly, only = set(), set()
    for name, f in files.items():
        if not f["areas"]:
            continue
        own = f["own"] - analyse.LIBRARY
        n = sum(inside(m) for m in own)
        web_only = "web client" in f["areas"] and not own
        if (own and n * 2 > len(own)) or web_only:
            mostly.add(name)
        if (own and n == len(own)) or web_only:
            only.add(name)
    return {"26.5 % (mostly)": mostly, "11.0 % (only)": only}


def kind_of(paths: list[str]) -> str:
    """04-whatif.py's of_diff."""
    src = [x for x in paths if x.startswith(SRC)]
    if not any(x.startswith(AREAS) for x in paths):
        return "touches none"
    if src and all(x.startswith(AREAS) for x in src):
        return "only"
    return "both"


def reds(data: Path, measure: dict) -> list[tuple[str, int, str, str, str]]:
    """(CR, PR, what went red, its name, where seen), each once per CR."""
    by_cr = {(c["batch"], c["cr"]): c["pr"] for c in measure["crs"] if c.get("pr")}
    out = {(cr, pr, "test file", f, where) for cr, pr, f, where in analyse.red_tests(data, measure)}
    for r in json.loads((data / "forge-red.json").read_text(encoding="utf-8")):
        m = re.match(r"chantier/batch-(\d+)/cr-(\d+)", r["branch"])
        if not m or (key := (int(m[1]), f"CR-{m[2]}")) not in by_cr:
            continue
        for job in r["said"].get("jobs", {}).values():
            for u in job["units"]:
                out.add((key[1], by_cr[key], "scenario unit", u, "CI"))
    for c in measure["crs"]:
        if not c.get("pr"):
            continue
        for g in c.get("gates", []):
            if g["ok"] is not False:
                continue
            if g["kind"] == "long gate":
                for u, x in (g.get("units") or {}).items():
                    if x.get("status") == "FAIL":
                        out.add((c["cr"], c["pr"], "scenario unit", u, "local log"))
            elif g["kind"] == "eval-dry-run":
                out.add((c["cr"], c["pr"], "dry run", "eval-dry-run", "local log"))
    return sorted(out)


def lost(what: str, name: str, kind: str, moved: set[str]) -> bool:
    if kind == "both":
        return False
    if kind == "only":
        return what != "test file" or name not in moved
    return what == "test file" and name in moved


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--code", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--test-log", type=Path, required=True)
    a = p.parse_args()
    measure = json.loads((a.data / "measure.json").read_text(encoding="utf-8"))
    changed = json.loads((a.data / "forge-files.json").read_text(encoding="utf-8"))
    files = analyse.test_files(a.code)
    sets = moved_sets(files)
    rows = []
    for cr, pr, what, name, where in reds(a.data, measure):
        if str(pr) not in changed:
            continue
        if what == "test file" and name not in files:
            continue  # the file is gone since: its area cannot be told (as in 02-analyse.py)
        rows.append((cr, pr, what, name, where, kind_of(changed[str(pr)])))
    out = ["# The split: red runs a CR would no longer have met", "",
           f"{len(rows)} reds of CRs of batches 24 to 33 with a PR (a test file, a scenario unit or"
           " a dry run, once per CR and where it was seen, from forge-red.json and the kept local logs of measure.json;"
           " red test files gone since are left out), replayed on 04-whatif.py's supposition.", "",
           "| CR | PR | what went red | name | seen in | the CR's diff | lost at 26.5 % |"
           " lost at 11.0 % |", "| --- | ---: | --- | --- | --- | --- | --- | --- |"]
    for cr, pr, what, name, where, kind in rows:
        got = [("LOST" if lost(what, name, kind, s) else "met") for s in sets.values()]
        out.append(f"| {cr} | {pr} | {what} | {name} | {where} | {kind} | {got[0]} | {got[1]} |")
    out += ["", "| moved | reds | lost | of them, test files of a CR touching none |"
            " of them, reds of a CR changing those areas only | CRs with a lost red |",
            "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for label, s in sets.items():
        gone = [r for r in rows if lost(r[2], r[3], r[5], s)]
        tally = Counter(r[5] for r in gone)
        out.append(f"| {label} | {len(rows)} | {len(gone)} | {tally['touches none']} |"
                   f" {tally['only']} | {len({r[0] for r in gone})} |")
    out += ["", f"CRs with a red: {len({r[0] for r in rows})}. Kinds of CR among the reds: "
            + ", ".join(f"{k}: {v}" for k, v in sorted(Counter(r[5] for r in rows).items())) + "."]
    text = "\n".join(out) + "\n"
    (a.data / "split-misses.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
