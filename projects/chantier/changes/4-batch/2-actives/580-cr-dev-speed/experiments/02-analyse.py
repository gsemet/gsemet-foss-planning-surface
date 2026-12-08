"""The figures behind 02-gates.md: test time per file and area, selection by changed path, the
local gates, CI jobs and the long gate. Read-only.

    python 02-analyse.py --code <code checkout> --data <log folder> --test-log <pytest log>

Needs `01-measure.py` and `02-forge-ci.py` run first (their JSON files in the log folder). The
pytest log is one run with `--durations=0 --durations-min=0` (see 02-time-check.py). Prints its
tables and writes `gates-figures.md` and `test-files.tsv` in the log folder.
"""

from __future__ import annotations

import argparse
import ast
import datetime as dt
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path

TESTS = "skills/chantier/scripts/cli/tests"
SRC = "skills/chantier/scripts/cli/src/chantier"
SPLIT = {"clients/web": "web client", "clients/tui": "terminal client", "board": "surface server",
         "hub": "forge hub", "writer": "surface writer"}
OUT: list[str] = []


def say(*lines: str) -> None:
    OUT.extend(lines)


def med(values: list[float], digits: int = 1) -> str:
    return f"{statistics.median(values):.{digits}f}" if values else "-"


# ---------------------------------------------------------------- the test files


def imports(path: Path) -> tuple[set[str], set[str], str]:
    """(chantier modules, local helper modules) a test file imports, and its text."""
    text = path.read_text(encoding="utf-8")
    mine, helpers = set(), set()
    for node in ast.walk(ast.parse(text)):
        names: list[str] = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            names = [node.module] + [f"{node.module}.{a.name}" for a in node.names]
        for name in names:
            if name == "chantier" or name.startswith("chantier."):
                mine.add(name)
            elif (path.parent / f"{name.split('.')[0]}.py").exists():
                helpers.add(name.split(".")[0])
    return mine, helpers, text


def modules_of(code: Path) -> set[str]:
    root = code / SRC
    out = set()
    for f in root.rglob("*.py"):
        rel = f.relative_to(root).with_suffix("")
        parts = [p for p in rel.parts if p != "__init__"]
        out.add(".".join(["chantier", *parts]))
    return out


def test_files(code: Path) -> dict[str, dict]:
    folder = code / TESTS
    known = modules_of(code)
    raw = {p.stem: imports(p) for p in folder.glob("*.py")}

    def closure(stem: str, seen: set[str]) -> set[str]:
        mine, helpers, _ = raw[stem]
        found = set(mine)
        for h in helpers - seen:
            if h != "conftest" and h in raw:
                seen.add(h)
                found |= closure(h, seen)
        return found

    out = {}
    for stem, (_, helpers, text) in raw.items():
        if not stem.startswith("test_"):
            continue
        used = {m for m in closure(stem, {stem}) if m in known and m != "chantier"}
        own = {m for m in raw[stem][0] if m in known and m != "chantier"}
        areas = set()
        for key, label in SPLIT.items():
            dotted = "chantier." + key.replace("/", ".")
            if any(m == dotted or m.startswith(dotted + ".") for m in own):
                areas.add(label)
        if re.search(r"clients[/\"' ,]+web|\"web\" */", text):
            areas.add("web client")
        out[f"tests/{stem}.py"] = {
            "modules": used, "own": own, "areas": areas, "seconds": 0.0, "cases": 0}
    return out


def durations(log: Path, files: dict[str, dict]) -> None:
    for m in re.finditer(r"^([\d.]+)s (setup|call|teardown) +\S*?(tests/\w+\.py)::",
                         log.read_text(encoding="utf-8", errors="replace"), re.M):
        if m[3] in files:
            files[m[3]]["seconds"] += float(m[1])
            files[m[3]]["cases"] += m[2] == "call"


# Modules of those packages that the whole CLI uses as a library (the journal's one append
# function and what it needs): left out of the "mostly" and "only" rules.
LIBRARY = {"chantier.hub", "chantier.hub.journal", "chantier.hub.state", "chantier.hub.times"}
DOTTED = tuple("chantier." + k.replace("/", ".") for k in SPLIT)


def split_report(files: dict[str, dict]) -> None:
    total = sum(f["seconds"] for f in files.values())

    def row(label: str, hit: list[dict]) -> str:
        s = sum(f["seconds"] for f in hit)
        return f"| {label} | {len(hit)} | {s:.0f} | {100 * s / total:.1f} % |"

    def inside(m: str) -> bool:
        return any(m == d or m.startswith(d + ".") for d in DOTTED)

    say("## Split: test time by what each file imports", "",
        f"{len(files)} test files, {total:.0f} s of test time summed over the workers. A file"
        " counts for an area when it imports one of its modules itself; for the web client, which"
        " is JavaScript, when it names its folder.", "",
        "| area | test files | test seconds | share |", "| --- | ---: | ---: | ---: |")
    for label in SPLIT.values():
        say(row(label, [f for f in files.values() if label in f["areas"]]))
    touching = [f for f in files.values() if f["areas"]]
    mostly, only = [], []
    for f in touching:
        own = f["own"] - LIBRARY
        n = sum(inside(m) for m in own)
        if (own and n * 2 > len(own)) or "web client" in f["areas"] and not own:
            mostly.append(f)
        if (own and n == len(own)) or "web client" in f["areas"] and not own:
            only.append(f)
    say(row("any of them (each file once)", touching),
        row("mostly in them (over half of its imports, library modules aside)", mostly),
        row("only in them (every import, library modules aside)", only), "")


def slowest(files: dict[str, dict], data: Path) -> None:
    total = sum(f["seconds"] for f in files.values())
    ranked = sorted(files.items(), key=lambda kv: -kv[1]["seconds"])
    (data / "test-files.tsv").write_text(
        "file\tseconds\tcases\tareas\n" + "".join(
            f"{n}\t{f['seconds']:.1f}\t{f['cases']}\t{','.join(sorted(f['areas'])) or '-'}\n"
            for n, f in ranked), encoding="utf-8", newline="\n")
    say("## Slowest test files", "", "| file | seconds | share |", "| --- | ---: | ---: |")
    for name, f in ranked[:12]:
        say(f"| {name} | {f['seconds']:.0f} | {100 * f['seconds'] / total:.1f} % |")
    for n in (10, 30, 60):
        say("", f"The {n} slowest files hold"
            f" {100 * sum(f['seconds'] for _, f in ranked[:n]) / total:.0f} % of the test time.")
    say("")


# ---------------------------------------------------------------- selection by changed path


def changed_modules(paths: list[str]) -> set[str]:
    out = set()
    for p in paths:
        if p.startswith(SRC + "/") and p.endswith(".py"):
            parts = [x for x in p[len(SRC) + 1:-3].split("/") if x != "__init__"]
            out.add(".".join(["chantier", *parts]))
    return out


def selected(files: dict[str, dict], paths: list[str], rule: str) -> set[str]:
    """The test files a rule would run for a diff. Both rules always run the files that import no
    chantier module (they read cards, docs and manifests) and the changed test files.
    `imports`: also the files importing a changed module. `package`: also the files importing
    any module of a changed module's top package; any other source file runs everything."""
    changed = changed_modules(paths)
    tests = {"tests/" + p.rsplit("/", 1)[1] for p in paths if p.startswith(TESTS + "/")}
    everything = any(
        p.startswith(("pyproject.toml", "uv.lock", TESTS + "/conftest")) for p in paths)
    if everything or any(t not in files for t in tests if not t.startswith("tests/test_")):
        return set(files)
    out = {n for n, f in files.items() if not f["modules"]} | (tests & set(files))
    for name, f in files.items():
        if rule == "imports" and f["modules"] & changed:
            out.add(name)
        elif rule == "package":
            tops = {".".join(m.split(".")[:2]) for m in changed}
            if {".".join(m.split(".")[:2]) for m in f["modules"]} & tops:
                out.add(name)
    return out


def red_tests(data: Path, measure: dict) -> list[tuple[str, int, str, str]]:
    """(CR, PR, test file, where it went red): CI red jobs and kept local check logs."""
    by_cr = {(f"{c['batch']:02d}", c["cr"]): c["pr"] for c in measure["crs"] if c.get("pr")}
    out = set()
    for r in json.loads((data / "forge-red.json").read_text(encoding="utf-8")):
        m = re.match(r"chantier/batch-(\d+)/cr-(\d+)", r["branch"])
        if not m or (key := (m[1], f"CR-{m[2]}")) not in by_cr:
            continue
        for job in r["said"].get("jobs", {}).values():
            for t in job["tests"]:
                out.add((key[1], by_cr[key], t.split("::")[0], "CI"))
    for c in measure["crs"]:
        for g in c.get("gates", []):
            for t in g.get("failed", []):
                if c.get("pr"):
                    out.add((c["cr"], c["pr"], t, "local log"))
    return sorted(out)


def selection_report(files: dict[str, dict], data: Path, measure: dict) -> None:
    changed = json.loads((data / "forge-files.json").read_text(encoding="utf-8"))
    total = sum(f["seconds"] for f in files.values())
    prs = [c["pr"] for c in measure["crs"] if c.get("pr") and str(c["pr"]) in changed
           and c.get("kind") != "release"]
    say("## Selection by changed path", "",
        f"{len(prs)} archived CRs (batches 24 to 33) with their PR's files, against the test files"
        " of today's head.", "",
        "| rule | median share of test time still run | mean | CRs that would run 90 % or more |",
        "| --- | ---: | ---: | ---: |")
    for rule in ("imports", "package"):
        shares = [sum(files[n]["seconds"] for n in selected(files, changed[str(p)], rule)) / total
                  for p in prs]
        say(f"| {rule} | {100 * statistics.median(shares):.0f} % |"
            f" {100 * statistics.mean(shares):.0f} % | {sum(s >= 0.9 for s in shares)} |")
    reds = red_tests(data, measure)
    say("", "Red tests of those CRs, and whether each rule would have run the red file:", "",
        "| CR | PR | test file | seen in | imports | package |", "| --- | ---: | --- | --- |"
        " --- | --- |")
    tally = defaultdict(int)
    for cr, pr, test, where in reds:
        if str(pr) not in changed or test not in files:
            say(f"| {cr} | {pr} | {test} | {where} | file gone since | file gone since |")
            continue
        got = {r: test in selected(files, changed[str(pr)], r) for r in ("imports", "package")}
        tally["total"] += 1
        for r, ok in got.items():
            tally[r] += ok
        say(f"| {cr} | {pr} | {test} | {where} | {'run' if got['imports'] else 'MISSED'} |"
            f" {'run' if got['package'] else 'MISSED'} |")
    say("", f"Of {tally['total']} red test files that still exist: `imports` would have run"
        f" {tally['imports']}, `package` {tally['package']}.", "")
    say("## Split: what the merged diffs touched", "",
        "| paths touched | CRs | share |", "| --- | ---: | ---: |")
    for key, label in SPLIT.items():
        n = sum(any(p.startswith(f"{SRC}/{key}/") for p in changed[str(x)]) for x in prs)
        say(f"| {label} (`{key}/`) | {n} | {100 * n / len(prs):.0f} % |")
    prefixes = tuple(f"{SRC}/{k}/" for k in SPLIT)
    some = sum(any(p.startswith(prefixes) for p in changed[str(x)]) for x in prs)
    alone = 0
    for x in prs:
        src = [p for p in changed[str(x)] if p.startswith(SRC + "/")]
        alone += bool(src) and all(p.startswith(prefixes) for p in src)
    say(f"| any of them | {some} | {100 * some / len(prs):.0f} % |",
        f"| source changes in them only | {alone} | {100 * alone / len(prs):.0f} % |", "")


# ---------------------------------------------------------------- local gates and CI


def when(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def gates_report(data: Path, measure: dict) -> None:
    say("## Local gate runs kept in the CR folders (the time each log states)", "",
        "Pytest's time for `just check` (lint and release notes are not in it), the `took` line for"
        " a whole dry run (17 cases or more; the others ran one case), the wall time for the long gate. A log that states no"
        " time is left out.", "",
        "| gate | batches | runs | median min | max min | red |", "| --- | --- | ---: | ---: |"
        " ---: | ---: |")
    for kind in ("just check", "eval-dry-run", "long gate"):
        for label, wanted in (("32 and 33", (32, 33)), ("24 to 31", range(24, 32))):
            runs = [g for c in measure["crs"] if c["batch"] in wanted
                    for g in c.get("gates", []) if g["kind"] == kind and g.get("own", 0) > 0.5
                    and (kind != "eval-dry-run" or g.get("cases", 0) >= 17)]
            minutes = [g["own"] for g in runs]
            say(f"| {kind} | {label} | {len(runs)} | {med(minutes)} |"
                f" {max(minutes, default=0):.1f} | {sum(g['ok'] is False for g in runs)} |")
    say("")


def ci_report(data: Path) -> None:
    jobs = json.loads((data / "forge-jobs.json").read_text(encoding="utf-8"))
    runs = {r["databaseId"]: r for r in
            json.loads((data / "forge-runs.json").read_text(encoding="utf-8"))}
    per: dict[str, list[float]] = defaultdict(list)
    whole = []
    for key, got in jobs.items():
        run, attempt = key.split("/")
        r = runs.get(int(run))
        if attempt != "last" or not r or not r["headBranch"].startswith(
                ("chantier/batch-32/", "chantier/batch-33/")):
            continue
        for j in got:
            if j["conclusion"] == "success":
                per[j["name"]].append(
                    (when(j["completedAt"]) - when(j["startedAt"])).total_seconds() / 60)
        if r["conclusion"] == "success" and r["attempt"] == 1:
            whole.append((when(r["updatedAt"]) - when(r["createdAt"])).total_seconds() / 60)
    say("## CI jobs on PR heads, batches 32 and 33 (successful jobs)", "",
        "| job | runs | median min | max min |", "| --- | ---: | ---: | ---: |")
    for name, values in sorted(per.items()):
        say(f"| {name} | {len(values)} | {med(values)} | {max(values):.1f} |")
    say(f"| the whole run, queued to done | {len(whole)} | {med(whole)} | {max(whole):.1f} |", "")


def long_gate_report(data: Path, measure: dict) -> None:
    runs = json.loads((data / "forge-runs.json").read_text(encoding="utf-8"))
    jobs = json.loads((data / "forge-jobs.json").read_text(encoding="utf-8"))
    logs = [(c, g) for c in measure["crs"] for g in c.get("gates", []) if g["kind"] == "long gate"]
    full = [g for _, g in logs if len(g.get("units", {})) >= 8]
    say("## The local long gate (Windows)", "",
        f"{len(logs)} kept logs (batches 24 to 33), {len(full)} of them whole runs.", "",
        f"Wall time of a whole run: median {med([g['wall'] for g in full if g.get('wall')])} min.",
        "", "| unit | runs | median s | max s | budget now s | runs over their budget |",
        "| --- | ---: | ---: | ---: | ---: | ---: |")
    names = sorted({u for g in full for u in g["units"]})
    for u in names:
        got = [g["units"][u] for g in full if u in g["units"]]
        say(f"| {u} | {len(got)} | {med([x['seconds'] for x in got], 0)} |"
            f" {max(x['seconds'] for x in got):.0f} | {got[-1]['budget']:.0f} |"
            f" {sum(x['seconds'] > x['budget'] for x in got)} |")
    say("", "Red local runs, and the CI `scenario` job at the same head. `min` is the wall time the"
        " log states; where it states none, the figure comes from the file times and is marked"
        " approximate:", "",
        "| batch | CR | head | min | CI scenario at that head |",
        "| ---: | --- | --- | ---: | --- |")
    seen = defaultdict(int)
    for c, g in logs:
        if g["ok"] is not False:
            continue
        mine = [r for r in runs if g["head"] and r["headSha"].startswith(g["head"][:7])
                and r["event"] == "pull_request"]
        said = "no CI run at that head"
        if mine:
            states = []
            for r in mine:
                got = jobs.get(f"{r['databaseId']}/last")
                if r["conclusion"] == "success":
                    states.append("success")
                elif got:
                    states += [j["conclusion"] for j in got if "scenario" in j["name"]]
            said = "red" if "failure" in states else "green" if states else said
        seen[said] += 1
        took = (f"{g['wall']:.1f}" if "wall" in g
                else f"{g['minutes']:.1f} (approximate: file times)")
        say(f"| {c['batch']} | {c['cr']} | {g['head'][:7]} | {took} | {said} |")
    say("", "Red local runs by what CI said: "
        + ", ".join(f"{k}: {v}" for k, v in sorted(seen.items())) + ".")
    total = sum(1 for _, g in logs if g["ok"] is not None)
    say(f"Kept logs with a result: {total}, red: {sum(g['ok'] is False for _, g in logs)}.", "")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--code", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--test-log", type=Path, required=True)
    a = p.parse_args()
    measure = json.loads((a.data / "measure.json").read_text(encoding="utf-8"))
    files = test_files(a.code)
    durations(a.test_log, files)
    gates_report(a.data, measure)
    ci_report(a.data)
    long_gate_report(a.data, measure)
    slowest(files, a.data)
    split_report(files)
    selection_report(files, a.data, measure)
    text = "\n".join(OUT) + "\n"
    (a.data / "gates-figures.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
