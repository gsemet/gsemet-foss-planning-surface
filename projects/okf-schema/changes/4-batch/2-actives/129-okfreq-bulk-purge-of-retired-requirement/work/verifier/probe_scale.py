"""C21: 1336 requirements, 672 retired, against the same bundle with one retired."""

from __future__ import annotations

import json
import time
from collections import Counter

from probe_common import *  # noqa: F403

C = "SwRS-DEMO-CORE-{:03d}".format
TOTAL, RETIRED = 1336, 672
COUNT_CMD = [str(PYTHON), "-B", str(Path(__file__).with_name("count_opens.py"))]
SWRS = TOTAL - 1
LIVE = list(range(RETIRED + 1, SWRS + 1))


def build(name: str, retired: int) -> Path:
    p = SCRATCH / "c21-scale" / name
    if (p / "docs/note.md").exists():
        return p
    p = new_project(f"c21-scale/{name}")
    write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
    for n in range(1, SWRS + 1):
        if n <= retired and n % 2:
            write_req(p, C(n), "superseded", f"superseded_by: ../core/{C(LIVE[n % len(LIVE)])}.md\n")
        elif n <= retired:
            write_req(p, C(n), "deprecated")
        else:
            write_req(p, C(n), "proposed")
    (p / "src").mkdir()
    (p / "src/a.py").write_text("".join(f"# @implements_req {C(n)}\n" for n in LIVE[:50]), encoding="utf-8")
    (p / "docs").mkdir()
    (p / "docs/note.md").write_text(f"{C(1)}\n", encoding="utf-8")
    ok(p, "update-coverage", "requirements")
    ok(p, "lint", "requirements")
    return p


def category(name: str, purged: set[str], changed: set[str]) -> str:
    if name.startswith("requirements/tiers/") and name.rsplit("/", 1)[-1][:-3] in purged:
        return "purged requirement"
    if name.startswith("requirements/tiers/") and "RS-" in name:
        return "changed requirement" if name in changed else "kept requirement"
    return name if not name.startswith("requirements/mappings/") else "mapping"


results = {}
for name, retired in (("many", RETIRED), ("one", 1)):
    start = time.time()
    p = build(name, retired)
    total = len(list((p / "requirements/tiers").rglob("*RS-*.md")))
    say(f"\n== {name}: {total} requirements, {retired} retired (built in {time.time() - start:.0f} s)")
    purged = {C(n) for n in range(1, retired + 1)}
    check(f"C21 {name} setup: size", total == TOTAL)
    for mode in ("preview", "yes"):
        q = p if mode == "preview" else copy(p, f"c21-scale/{name}-yes")
        out = q.parent / f"opens-{name}-{mode}.json"
        before = snapshot(q)
        start = time.time()
        result = run(q, str(out), str(q), "purge", "--path", "requirements", *(["--yes"] if mode == "yes" else []),
                     cmd=COUNT_CMD, show=False)
        elapsed = time.time() - start
        after = snapshot(q)
        diff = difference(before, after)
        lines = result.stdout.splitlines()
        say(f"{mode}: exit={result.returncode} in {elapsed:.0f} s; first line: {lines[0] if lines else ''}")
        say("\n".join(lines[-3:]), q)
        if mode == "yes":
            check(f"C21 {name} --yes succeeds, {retired} files gone", result.returncode == 0
                  and len([x for x in diff["removed"] if x.endswith(".md")]) == retired, result.stderr[-2000:])
        else:
            check(f"C21 {name} preview exit 0, unchanged", result.returncode == 0 and before == after,
                  result.stderr[-2000:])
            changed_names = {l.strip() for l in lines if l.startswith("  requirements/") and ": " not in l}
        counts = {k.lower(): v for k, v in json.loads(out.read_text("utf-8")).items()}
        known = {f.lower() for f in before}
        table: dict[str, Counter[int]] = {}
        for file in before:
            if before[file] == "dir" or file.startswith(".git"):
                continue
            table.setdefault(category(file, purged, changed_names), Counter())[counts.get(file.lower(), 0)] += 1
        for file in counts:
            if file not in known:
                table.setdefault("new or temporary", Counter())[counts[file]] += 1
        results[name, mode] = {k: dict(sorted(v.items())) for k, v in sorted(table.items())}
        say(f"opens per file (category: {{times opened: number of files}}): {results[name, mode]}")

for mode in ("preview", "yes"):
    many, one = results["many", mode], results["one", mode]
    keys = sorted(set(many) | set(one))
    different = {k: (sorted(many.get(k, {})), sorted(one.get(k, {}))) for k in keys
                 if k in many and k in one and set(many[k]) != set(one[k])}
    check(f"C21 {mode}: each kind of project file is opened as often with {RETIRED} retired as with one",
          not different, str(different))
    say(f"categories only on one side: {[k for k in keys if (k in many) != (k in one)]}")
save("c21-scale.log")
