"""Verifier driver of CR-125: real CLI runs on scratch projects, transcripts to evidence/.

Usage: python drive.py <worktree> <clone>
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

WT = Path(sys.argv[1])
CLONE = Path(sys.argv[2]).as_posix()
WORK = Path(__file__).resolve().parents[1]
S = WORK / "scratch" / "v3"
EV = WORK / "verifier" / "evidence"
HEAD = [str(WT / ".venv/Scripts/okfreq.exe")]
BASE = ["uvx", "--python", "3.12", "--from", f"git+file:///{CLONE}@5bfe42a", "okfreq"]
LOG: list[str] = []
FAILS: list[str] = []


def clean(text: str) -> str:
    home = Path.home()
    for path, name in ((WORK / "scratch", "<scratch>"), (WT, "<worktree>"), (home, "<home>")):
        for form in (str(path).replace("\\", "\\\\"), str(path), path.as_posix()):
            text = text.replace(form, name)
    return text.replace("\r\n", "\n")


def say(text: str = "") -> None:
    LOG.append(clean(text))


def check(name: str, condition: bool, detail: object = "") -> None:
    say(f"CHECK {'pass' if condition else 'FAIL'}: {name}")
    if not condition:
        FAILS.append(clean(f"{name}: {detail}"))


def run(cwd: Path, *args: str, tool: list[str] = HEAD, show: bool = True):
    proc = subprocess.run([*tool, *args], cwd=cwd, capture_output=True, check=False)
    proc.out = proc.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    proc.err = proc.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    if show:
        label = "head" if tool is HEAD else "5bfe42a"
        say(f"{label}$ okfreq {' '.join(args)}")
        if proc.out:
            say(proc.out.rstrip("\n"))
        if proc.err:
            say("[stderr] " + proc.err.rstrip("\n"))
        say(f"[exit {proc.returncode}]")
    return proc


def save_log(name: str) -> None:
    EV.mkdir(parents=True, exist_ok=True)
    (EV / name).write_text("\n".join(LOG) + "\n", encoding="utf-8")
    LOG.clear()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def project(name: str, strs: int, swrs: int) -> Path:
    """Build a real project with the CLI's own commands."""
    root = S / name
    root.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    assert run(root, "init", "requirements", show=False).returncode == 0
    common = ["--path", "requirements", "--project", "demo", "--description"]
    for number in range(1, strs + 1):
        p = run(root, "new", "strs", f"Need {number}", *common,
                f"The need {number} capability SHALL work.", "--user-need", "Users need it.", show=False)
        assert p.returncode == 0, p.err
    for number in range(1, swrs + 1):
        p = run(root, "new", "swrs", f"Behaviour {number}", *common,
                f"The behaviour {number} capability SHALL work.",
                "--derives-from", "StRS-default-001", show=False)
        assert p.returncode == 0, p.err
    return root


def trace(root: Path, name: str, tool: list[str] = HEAD) -> str:
    proc = run(root, "trace", "requirements", "--json", tool=tool, show=False)
    assert proc.returncode == 0, proc.err
    (root / name).write_bytes(proc.stdout)
    return proc.out


def sw(number: int) -> str:
    return f"SwRS-default-{number:03d}"


def m(verb: str, number: int, fragment: int | None = None) -> str:
    return f"# @{verb}_req {sw(number)}" + (f"#S{fragment}" if fragment else "")


# --- V1 / V2: same project, both versions ---------------------------------------------------------

S.mkdir(parents=True, exist_ok=True)
p1 = project("p1", 2, 0)
for number, origin in ((1, 1), (2, 2)):
    assert run(p1, "new", "swrs", f"Behaviour {number}", "--path", "requirements", "--project", "demo",
               "--description", f"The behaviour {number} capability SHALL work.",
               "--derives-from", f"StRS-default-00{origin}", show=False).returncode == 0
config = p1 / "requirements/config.yml"
text = config.read_text(encoding="utf-8")
line = "  default: {source_dirs: [src], test_dirs: [tests]}"
assert line in text, text
write(config, text.replace(line, line + "\n  again: {source_dirs: [src], test_dirs: [tests]}"))
write(p1 / "src/export.py", f"{m('implements', 1, 1)}\n\n{m('implements', 1)}\n")
write(p1 / "tests/test_a.py",
      f"{m('tests', 1, 1)}\n\n{m('tests', 1)}\n# @tests_req StRS-default-001#S2\n"
      "# @accepts_req StRS-default-001#S1\n# @tests_req NOPE-1\n")
write(p1 / "tests/test_b.py", f"{m('tests', 1, 1)}\n")

say("V1: the command and the key, before (5bfe42a) and after (head)")
base_help = run(p1, "trace-compare", "--help", tool=BASE)
head_help = run(p1, "trace-compare", "--help")
check("5bfe42a has no trace-compare", base_help.returncode == 2 and "No such command" in base_help.err, base_help.err)
check("head has trace-compare", head_help.returncode == 0)
old = trace(p1, "old.json", tool=BASE)
new = trace(p1, "new.json")
say(f"keys at 5bfe42a: {list(json.loads(old))}")
say(f"keys at head:    {list(json.loads(new))}")
check("marker_counts is only at head, last", "marker_counts" not in json.loads(old) and list(json.loads(new))[-1] == "marker_counts")
save_log("v1-before-after.log")

say("V2: one project (a second scope `again` reads src and tests a second time)")
for file in ("src/export.py", "tests/test_a.py", "tests/test_b.py"):
    say(f"--- {file}\n{(p1 / file).read_text(encoding='utf-8').rstrip()}")


def entry(implements=None, tests=None, accepts=None, tf=None, af=None):
    return {"implements": {"files": implements or {}, "fragments": {}},
            "tests": {"files": tests or {}, "fragments": tf or {}},
            "accepts": {"files": accepts or {}, "fragments": af or {}}}


expected = {
    "StRS-default-001": entry(tests={"tests/test_a.py": 1}, accepts={"tests/test_a.py": 1}, tf={"S2": 1}, af={"S1": 1}),
    "StRS-default-002": entry(),
    sw(1): entry(implements={"src/export.py": 2}, tests={"tests/test_a.py": 2, "tests/test_b.py": 1}, tf={"S1": 2}),
    sw(2): entry(),
}
counts = json.loads(new)["marker_counts"]
say("marker_counts at head:\n" + json.dumps(counts, indent=1))
check("C1 marker_counts equals the expected dict, in load order", counts == expected and list(counts) == list(expected), counts)
check("C1 unknown ID absent from marker_counts, present in missing_ids", "NOPE-1" not in counts and json.loads(new)["missing_ids"] == ["NOPE-1"])
stripped = json.loads(new)
stripped.pop("marker_counts")
check("C2 head JSON minus marker_counts == 5bfe42a stdout, text and key order", json.dumps(stripped, indent=2) + "\n" == old, old)
s_old = run(p1, "trace", "requirements", tool=BASE)
s_new = run(p1, "trace", "requirements")
check("C2 summary line unchanged", s_old.out == s_new.out)
reports = {}
for label, tool in (("base", BASE), ("head", HEAD)):
    p = run(p1, "generate-report", "requirements", "--output-json", f"report-{label}.json", tool=tool, show=False)
    assert p.returncode == 0, p.err
    report = json.loads((p1 / f"report-{label}.json").read_text(encoding="utf-8"))
    for key in ("generated_at", "generated_by"):
        report.pop(key, None)
    reports[label] = report
say(f"generate-report: format_version base={reports['base'].get('format_version')} head={reports['head'].get('format_version')}; "
    f"keys equal: {list(reports['base']) == list(reports['head'])}; content equal without generated_*: {reports['base'] == reports['head']}")
check("report does not carry marker_counts, same content as 5bfe42a",
      "marker_counts" not in json.dumps(reports["head"]) and reports["base"] == reports["head"])

say("\nthis repository's bundle, both versions")
repo_old = run(WT, "trace", "requirements", "--json", tool=BASE, show=False).out
repo_new = run(WT, "trace", "requirements", "--json", show=False).out
stripped = json.loads(repo_new)
stripped.pop("marker_counts")
check("C2 repository bundle: head minus marker_counts == 5bfe42a", json.dumps(stripped, indent=2) + "\n" == repo_old)

say("\nC6: the real 0.21.0 trace of the same project")
write(p1 / "empty.yml", "{}\n")
older = ("{f} has no marker counts: it was made by an older okfreq. Run \"okfreq trace --json\" again "
         "with this version, on the same state of the project.")
for before, after in (("old.json", "new.json"), ("new.json", "old.json")):
    p = run(p1, "trace-compare", before, after, "--mapping", "empty.yml")
    check(f"C6 refused as {'before' if before == 'old.json' else 'after'}",
          (p.returncode, p.out, p.err) == (2, "", f"Error: {older.format(f='old.json')}\n"), p.err)

say("\nspec section 3: comparison in memory, without files")
code = ("from pathlib import Path\n"
        "from okf_schema.okfreq.core import marker_scan\n"
        "from okf_schema.okfreq.trace_compare import compare_traces\n"
        "c = marker_scan(Path('requirements'))['marker_counts']\n"
        "print(compare_traces(c, c, {}).summary)\n")
p = subprocess.run([str(WT / ".venv/Scripts/python.exe"), "-c", code], cwd=p1, capture_output=True, text=True, check=False)
say(f"compare_traces(marker_scan(...)['marker_counts'], same, {{}}).summary -> {p.stdout.strip()} [exit {p.returncode}] {p.stderr}")
check("in-memory comparison works", p.returncode == 0 and p.stdout.startswith("OK: 4 requirements before"))
save_log("v2-counts-and-compatibility.log")

# --- V4: results ----------------------------------------------------------------------------------

p2 = project("p2", 1, 9)
docs = {}
for number in range(1, 10):
    (found,) = (p2 / "requirements/tiers").rglob(f"{sw(number)}.md")
    docs[number] = (found, found.read_bytes())


def state(name: str, reqs: list[int], files: dict[str, list[str]]) -> None:
    for number, (path, data) in docs.items():
        if number in reqs:
            path.write_bytes(data)
        else:
            path.unlink(missing_ok=True)
    for folder in ("src", "tests"):
        shutil.rmtree(p2 / folder, ignore_errors=True)
        (p2 / folder).mkdir()
    for file, lines in files.items():
        write(p2 / file, "\n\n".join(lines) + "\n")
    trace(p2, name)


def case(title: str, before, after, mapping: dict, code: int, lines: list[str]) -> None:
    say(f"\n## {title}")
    state("before.json", *before)
    state("after.json", *after)
    for label, (reqs, files) in (("before", before), ("after", after)):
        say(f"{label}: SwRS numbers {reqs}; markers " +
            "; ".join(f"{f}: {[x.split('default-')[1] + ' ' + x.split()[1][1:-4] for x in ls]}" for f, ls in files.items()))
    yml = "".join(f"{k}: {'null' if v is None else v}\n" for k, v in mapping.items()) or "{}\n"
    write(p2 / "map.yml", yml)
    write(p2 / "map.json", json.dumps(mapping) + "\n")
    say("map.yml:\n" + yml.rstrip())
    p = run(p2, "trace-compare", "before.json", "after.json", "--mapping", "map.yml")
    j = run(p2, "trace-compare", "before.json", "after.json", "--mapping", "map.json", show=False)
    got = p.out.splitlines()
    check(f"{title}: exit {code}, exact output", p.returncode == code and got == lines and p.err == "", (p.returncode, got, p.err))
    check(f"{title}: map.json gives the same output and exit code", (j.returncode, j.out, j.err) == (p.returncode, p.out, p.err), j.out)


def ok(before: int, after: int, mapped: int) -> str:
    return (f"OK: {before} requirement{'' if before == 1 else 's'} before, {after} after, {mapped} mapped; "
            "files, marker counts and scenario fragments are the same.")


A, B, T = "src/a.py", "src/b.py", "tests/test_a.py"
say("V4: differences and preserved evidence, each on traces of a real project (one StRS always there)")
full_before = ([1, 2, 3, 4, 5, 8, 9], {
    A: [m("implements", 1)], "tests/t1.py": [m("tests", 1, 1)], "tests/t2.py": [m("tests", 2, 1), m("tests", 3, 1)],
    "tests/t3.py": [m("tests", 3, 2)], "tests/t4.py": [m("accepts", 4, 1)], "src/e.py": [m("implements", 5)],
    "src/u.py": [m("implements", 9), m("implements", 9), m("implements", 9)]})
full_after = ([5, 6, 7, 9], {
    A: [m("implements", 6)], "tests/t1.py": [m("tests", 6, 1)], "tests/t2.py": [m("tests", 7, 1), m("tests", 7, 1)],
    "tests/t3.py": [m("tests", 7, 2)], "tests/t4.py": [m("accepts", 5, 1)], "src/e.py": [m("implements", 5)],
    "src/u.py": [m("implements", 9), m("implements", 9), m("implements", 9)]})
case("C3 rename, merge, join an existing one, null without marker, unmapped", full_before, full_after,
     {sw(1): sw(6), sw(2): sw(7), sw(3): sw(7), sw(4): sw(5), sw(8): None}, 0, [ok(8, 5, 5)])
case("C3 swap of two IDs", ([1, 2], {A: [m("implements", 1)], B: [m("implements", 2)]}),
     ([1, 2], {A: [m("implements", 2)], B: [m("implements", 1)]}), {sw(1): sw(2), sw(2): sw(1)}, 0, [ok(3, 3, 2)])
same = ([1, 2], {A: [m("implements", 1)], T: [m("tests", 2, 1)]})
case("C3 {} on two equal traces", same, same, {}, 0, [ok(3, 3, 0)])

r = f"{sw(6)} (from {sw(1)})"
one = "1 difference in 1 requirement."
two1 = "2 differences in 1 requirement."
case("C4 file lost (merge: both old IDs named)", ([1, 2], {T: [m("tests", 1)], "tests/test_b.py": [m("tests", 2)]}),
     ([6], {"tests/test_b.py": [m("tests", 6), m("tests", 6)]}), {sw(1): sw(6), sw(2): sw(6)}, 1,
     [f"{sw(6)} (from {sw(1)}, {sw(2)}): tests: file lost: {T}", one])
case("C4 file added", ([1], {A: [m("implements", 1), m("implements", 1)]}),
     ([6], {A: [m("implements", 6)], B: [m("implements", 6)]}), {sw(1): sw(6)}, 1,
     [f"{r}: implements: file added: {B}", one])
case("C4 repeated marker removed, its file keeps another one",
     ([1], {T: [m("tests", 1), m("tests", 1)], "tests/test_b.py": [m("tests", 1)] * 3}),
     ([6], {T: [m("tests", 6)], "tests/test_b.py": [m("tests", 6)] * 3}), {sw(1): sw(6)}, 1,
     [f"{r}: tests: 5 markers before, 4 after", one])
case("C4 a fragment count", ([1], {T: [m("tests", 1, 2), m("tests", 1, 2)]}),
     ([6], {T: [m("tests", 6, 2), m("tests", 6)]}), {sw(1): sw(6)}, 1,
     [f"{r}: tests #S2: 2 markers before, 1 after", one])
case("C4 a marker moved from #S1 to #S2, nothing else", ([1], {T: [m("tests", 1, 1)]}),
     ([1], {T: [m("tests", 1, 2)]}), {}, 1,
     [f"{sw(1)}: tests #S1: 1 marker before, 0 after", f"{sw(1)}: tests #S2: 0 markers before, 1 after", two1])
case("C4 expected, not there", ([1], {T: [m("tests", 1)]}), ([], {}), {sw(1): sw(6)}, 1,
     [f"{r}: not in the after file", one])
case("C4/C5 a requirement with no marker disappears", ([1, 2], {T: [m("tests", 1)]}), ([1], {T: [m("tests", 1)]}), {}, 1,
     [f"{sw(2)}: disappeared, and the mapping does not name it", one])
case("C4/C5 a requirement with no marker appears", ([1], {T: [m("tests", 1)]}), ([1, 6], {T: [m("tests", 1)]}), {}, 1,
     [f"{sw(6)}: appeared, and the mapping does not name it", one])
case("C4 null had markers", ([1], {A: [m("implements", 1)], T: [m("tests", 1), m("tests", 1)]}), ([], {}),
     {sw(1): None}, 1, [f"{sw(1)}: mapped to null but had 3 markers (implements 1, tests 2)", one])
case("C15 Q1 A: the old ID still has a marker", ([1], {T: [m("tests", 1)]}),
     ([1, 6], {T: [m("tests", 6)], "tests/test_b.py": [m("tests", 1)]}), {sw(1): sw(6)}, 1,
     [f"{sw(1)}: mapped to {sw(6)} but still has 1 marker", one])
case("C15 Q1 A: the old ID stays with no marker", ([1], {T: [m("tests", 1)]}), ([1, 6], {T: [m("tests", 6)]}),
     {sw(1): sw(6)}, 0, [ok(2, 3, 1)])
case("natural order, several requirements, plural summary", ([2, 3, 1], {T: [m("tests", 3), m("tests", 2), m("tests", 1, 1)]}),
     ([1], {T: [m("tests", 1, 2)]}), {}, 1,
     [f"{sw(1)}: tests #S1: 1 marker before, 0 after", f"{sw(1)}: tests #S2: 0 markers before, 1 after",
      f"{sw(2)}: disappeared, and the mapping does not name it", f"{sw(3)}: disappeared, and the mapping does not name it",
      "4 differences in 3 requirements."])

say("\n## C15 Q1 A on the flow of `okfreq supersede`")
state("before.json", [1], {T: [m("tests", 1), m("tests", 1)]})
state("after.json", [1, 6], {T: [m("tests", 6), m("tests", 6)]})
assert run(p2, "supersede", sw(1), sw(6), "--path", "requirements", "--yes").returncode == 0
trace(p2, "after.json")
write(p2 / "map.yml", f"{sw(1)}: {sw(6)}\n")
p = run(p2, "trace-compare", "before.json", "after.json", "--mapping", "map.yml")
check("superseded old ID without marker is accepted", p.returncode == 0 and p.out.startswith("OK: "), p.out)

say("\n## C15 Q2 A: the mapping names an old ID absent from the before file")
write(p2 / "typo.yml", "SwRS-default-099: SwRS-default-006\n")
p = run(p2, "trace-compare", "before.json", "after.json", "--mapping", "typo.yml")
check("Q2 exit 2 and message", (p.returncode, p.out, p.err) == (2, "", "Error: typo.yml: SwRS-default-099 is not in the before file.\n"), p.err)
save_log("v4-results.log")

# --- V5: unusable input, read-only ----------------------------------------------------------------

u = S / "u"
u.mkdir()
good = (p1 / "new.json").read_bytes()
(u / "good.json").write_bytes(good)
(u / "older.json").write_bytes((p1 / "old.json").read_bytes())
trace_obj = json.loads(good)
broken = json.loads(good)
broken["marker_counts"][sw(1)]["tests"]["files"]["tests/test_a.py"] = "2"
files = {
    "notatrace.json": "[]", "other.json": '{"tested": {}}', "badcounts.json": json.dumps(broken),
    "cut.json": "{", "empty.yml": "{}\n", "ok-map.yml": "{}\n", "cut-map.json": "{", "cut-map.yml": "a: [\n",
    "list.yml": "- a\n", "list.json": '[["a", "b"]]', "list-value.yml": f"{sw(1)}: [a, b]\n",
    "number-value.json": json.dumps({sw(1): 2}), "number-key.yml": "12: a\n",
    "twice.yml": f"{sw(1)}: a\n{sw(1)}: b\n", "twice.json": f'{{"{sw(1)}": "a", "{sw(1)}": "b"}}',
    "unknown.yml": "Z-9: a\n", "differs.yml": f"{sw(1)}: null\n",
}
for name, text in files.items():
    write(u / name, text)


def snapshot():
    return {p.name: (hashlib.sha256(p.read_bytes()).hexdigest()[:12], p.stat().st_mtime_ns) for p in sorted(u.iterdir())}


untouched = snapshot()
say("V5: every row of the table of unusable input (exact stderr, stdout empty)")
older_msg = older.format(f="older.json")
rows = [
    ("older before", ("older.json", "good.json", "ok-map.yml"), older_msg, True),
    ("older after", ("good.json", "older.json", "ok-map.yml"), older_msg, True),
    ("not a trace (list)", ("notatrace.json", "good.json", "ok-map.yml"), 'notatrace.json is not the output of "okfreq trace --json".', True),
    ("not a trace (object)", ("good.json", "other.json", "ok-map.yml"), 'other.json is not the output of "okfreq trace --json".', True),
    ("malformed counts", ("good.json", "badcounts.json", "ok-map.yml"), f"badcounts.json has unreadable marker counts for {sw(1)}.", True),
    ("unreadable JSON trace", ("cut.json", "good.json", "ok-map.yml"), "cut.json cannot be read as JSON: ", False),
    ("unreadable JSON mapping", ("good.json", "good.json", "cut-map.json"), "cut-map.json cannot be read as JSON: ", False),
    ("unreadable YAML mapping", ("good.json", "good.json", "cut-map.yml"), "cut-map.yml cannot be read as YAML: ", False),
    ("not a mapping (yml list)", ("good.json", "good.json", "list.yml"), "list.yml is not a mapping of old ID to new ID.", True),
    ("not a mapping (json list)", ("good.json", "good.json", "list.json"), "list.json is not a mapping of old ID to new ID.", True),
    ("list value", ("good.json", "good.json", "list-value.yml"), f"list-value.yml: {sw(1)} must map to one ID or to null.", True),
    ("number value", ("good.json", "good.json", "number-value.json"), f"number-value.json: {sw(1)} must map to one ID or to null.", True),
    ("number key", ("good.json", "good.json", "number-key.yml"), "number-key.yml: the ID 12 must be a text; put it in quotes.", True),
    ("twice yml", ("good.json", "good.json", "twice.yml"), f"twice.yml: {sw(1)} is there twice.", True),
    ("twice json", ("good.json", "good.json", "twice.json"), f"twice.json: {sw(1)} is there twice.", True),
    ("unknown old ID", ("good.json", "good.json", "unknown.yml"), "unknown.yml: Z-9 is not in the before file.", True),
]
for title, (before, after, mapping), message, exact in rows:
    say(f"\n## {title}")
    p = run(u, "trace-compare", before, after, "--mapping", mapping)
    want = f"Error: {message}"
    good_line = p.err == want + "\n" if exact else (p.err.startswith(want) and p.err.count("\n") == 1)
    check(f"{title}: exit 2, empty stdout, one Error line, no traceback",
          p.returncode == 2 and p.out == "" and good_line and "Traceback" not in p.err, (p.returncode, p.out, p.err))
for title, args in (("missing file", ("good.json", "absent.json", "--mapping", "ok-map.yml")),
                    ("missing --mapping", ("good.json", "good.json")),
                    ("missing mapping file", ("good.json", "good.json", "--mapping", "absent.yml"))):
    say(f"\n## {title}")
    p = run(u, "trace-compare", *args)
    check(f"{title}: exit 2, empty stdout", p.returncode == 2 and p.out == "" and "Error: " in p.err and "Traceback" not in p.err)
say("\n## C10: folder unchanged after an OK, a difference and errors")
codes = [run(u, "trace-compare", "good.json", "good.json", "--mapping", name).returncode
         for name in ("ok-map.yml", "differs.yml", "list.yml")]
now = snapshot()
say(f"exit codes {codes}; {len(untouched)} files before, {len(now)} after; names, sha256 and mtime equal: {now == untouched}")
check("C10 nothing written", codes == [0, 1, 2] and now == untouched)
save_log("v5-unusable-input.log")

# --- hostile input beyond the specification: never exit 1 with a traceback -------------------------

h = S / "h"
h.mkdir()
(h / "good.json").write_bytes(good)
surrogate = json.loads(good)
surrogate["marker_counts"]["\ud800"] = entry()
hostile = {
    "alias-cycle.yml": b"&a {x: *a}\n", "merge.yml": b"<<: {a: b}\n", "tag.yml": b"!!python/object:os.system {a: b}\n",
    "int-tag.yml": b"a: !!int x\n", "date.yml": b"a: 2026-13-45\n", "comments.yml": b"# nothing\n",
    "bom-only.yml": b"\xef\xbb\xbf", "utf16-nobom.yml": "a: b\n".encode("utf-16-le"), "binary.yml": bytes(range(256)),
    "huge.yml": b"a: " + b"9" * 6000 + b"\n", "nl-key.json": b'{"a\\nb": "c"}', "ctrl.json": b'{"a\\u001b[2J": "c"}',
    "space-value.json": b'{"a": "  "}', "null-doc.json": b"null", "deep.yml": b"a: " + b"{a: " * 3000,
}
say("Hostile input (mapping side, then trace side)")
for name, data in hostile.items():
    (h / name).write_bytes(data)
    p = run(h, "trace-compare", "good.json", "good.json", "--mapping", name)
    check(f"{name}: exit 2, no traceback", p.returncode == 2 and p.out == "" and "Traceback" not in p.err, (p.returncode, p.err[-300:]))
write(h / "e.yml", "{}\n")
traces = {
    "huge-count.json": b'{"marker_counts": {"a": {"implements": {"files": {"f": ' + b"9" * 6000 + b'}, "fragments": {}}}}}',
    "deep.json": b"[" * 100000, "nan.json": b'{"marker_counts": NaN}', "empty.json": b"",
    "surrogate.json": json.dumps(surrogate).encode(),
}
for name, data in traces.items():
    (h / name).write_bytes(data)
    p = run(h, "trace-compare", name, "good.json", "--mapping", "e.yml")
    wanted = (1,) if name == "surrogate.json" else (2,)
    check(f"{name}: exit {wanted[0]}, no traceback", p.returncode in wanted and "Traceback" not in p.err, (p.returncode, p.err[-300:]))
save_log("hostile-input.log")

# --- V6: this repository --------------------------------------------------------------------------

v6 = S / "r"
v6.mkdir()
say("V6: C11 on this repository's bundle at the head")
p = run(WT, "trace", "requirements", "--json", show=False)
say(f"head$ okfreq trace requirements --json > <scratch>/v/r/self.json   [exit {p.returncode}]")
(v6 / "self.json").write_bytes(p.stdout)
data = json.loads(p.out)
ids = []
for doc in (WT / "requirements/tiers").rglob("*RS-*.md"):
    for front in doc.read_text(encoding="utf-8").split("\n"):
        if front.startswith("id: "):
            ids.append(front[4:].strip())
            break
say(f"requirement documents under requirements/tiers: {len(ids)}; entries of marker_counts: {len(data['marker_counts'])}; same IDs: {set(ids) == set(data['marker_counts'])}")
check("C11 every requirement listed", set(ids) == set(data["marker_counts"]) and len(ids) == len(data["marker_counts"]))
with_none = [k for k, v in data["marker_counts"].items() if not any(v[x]["files"] for x in v)]
say(f"requirements with no marker, still listed: {len(with_none)}")
write(v6 / "e.yml", "{}\n")
p = run(v6, "trace-compare", "self.json", "self.json", "--mapping", "e.yml")
check("C11 compared with itself is OK", p.returncode == 0 and p.out == ok(len(ids), len(ids), 0) + "\n", p.out)
key = "SwRS-OKFSCHEMA-OKFREQ-021"
lowered = json.loads(json.dumps(data))
table = lowered["marker_counts"][key]["tests"]["files"]
file = next(f for f, n in table.items() if n > 1)
say(f"lowered in the after file: {key} tests {file}: {table[file]} -> {table[file] - 1}")
table[file] -= 1
(v6 / "lowered.json").write_text(json.dumps(lowered, indent=2), encoding="utf-8")
p = run(v6, "trace-compare", "self.json", "lowered.json", "--mapping", "e.yml")
check("C11 lowered count: exit 1 and names it", p.returncode == 1 and p.out.startswith(f"{key}: tests: "), p.out)
save_log("v6-this-repository.log")

print(f"FAILS: {len(FAILS)}")
for item in FAILS:
    print(" -", item)
