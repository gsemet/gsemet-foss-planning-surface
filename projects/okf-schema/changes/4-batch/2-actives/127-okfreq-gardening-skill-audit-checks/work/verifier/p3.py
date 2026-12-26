"""C3, C4 (key absent, clean navigation), C7, C8, absolute folder outside, (?i) id_pattern."""

import json
import shutil

from common import *  # noqa: F403

MODES = ["linked-swrs", "linked-swrs-and-validation-test", "linked-swrs-and-acceptance-paths"]


def short(out):
    return [
        line.split(" has no ")[0].rsplit(": ", 1)[-1] + " |no " + line.split(" has no ")[1].split(" of config.yml")[0]
        if " has no " in line
        else line
        for line in out.splitlines()
    ]


def show(args):
    code, out = run(args, quiet=True)
    say("$ okfreq", *args)
    for line in short(out):
        say("   ", line)
    say(f"    [exit {code}] traceback={'Traceback' in out}")
    return code, out


say("=== C3")
root = project("c3")
strs = new(root, "strs", "A user reads reports")
noimpl, notest, none, onetwo, wrong, accepts = (
    new(root, "swrs", f"Do item {n}", "--derives-from", strs) for n in range(1, 7)
)
for ident in (onetwo, wrong):
    add_front(doc(root, ident), "scenarios:\n- id: S1\n  title: First\n- id: S2\n  title: Second")
write(root / "src/a.py", "".join(marker("implements", i) for i in (notest, onetwo, wrong, accepts)))
write(root / "tests/test_a.py", marker("tests", noimpl) + marker("tests", onetwo, "#S1") + marker("tests", wrong, "#S9") + marker("accepts", accepts))
say(f"noimpl={noimpl} notest={notest} none={none} one-of-two={onetwo} wrong-fragment={wrong} accepts-only={accepts}")
seen = {}
for mode in MODES:
    set_key(root, "strs_test_coverage_mode", mode)
    say(f"--- mode {mode}")
    code, out = show(["validate", root])
    seen[mode] = w006(out)
say("W006 identical in the three modes:", seen[MODES[0]] == seen[MODES[1]] == seen[MODES[2]], "| count", [len(v) for v in seen.values()])

say("\n=== C4, key absent, clean navigation")
root = project("c4b")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
write(root / "tests/test_a.py", marker("tests", a))
run(["lint", root], quiet=True)
say("config has missing_markers:", "missing_markers" in config(root).read_text())
for args in (["validate", root], ["lint", root, "--check"], ["lint", root]):
    show(args)

say("\n=== C7")
root = project("c7")
strs = new(root, "strs", "A user reads reports")
new(root, "swrs", "Read one report", "--derives-from", strs)
run(["lint", root], quiet=True)
base_text = config(root).read_text(encoding="utf-8")
scope_line = next(l for l in base_text.splitlines() if l.strip().startswith("default:"))
for label, block in [("empty", "scopes: {}"), ("null", "scopes:"), ("list", "scopes: [default]"), ("empty string", "scopes: ''")]:
    for mode in MODES:
        for level in (None, "error"):
            config(root).write_text(base_text.replace("scopes:\n" + scope_line, block), encoding="utf-8")
            assert block in config(root).read_text()
            set_key(root, "strs_test_coverage_mode", mode)
            set_key(root, "missing_markers", level)
            results = []
            for args in (["validate", root], ["validate", root, "--json"], ["lint", root, "--check"], ["lint", root], ["status", root]):
                code, out = run(args, quiet=True)
                results.append((args[0], code, "Traceback" in out))
            say(f"scopes {label:12} mode {mode:32} level {level or '-':5}:", [f"{n}={c}{' TRACEBACK' if t else ''}" for n, c, t in results])
config(root).write_text(base_text.replace("scopes:\n" + scope_line, "scopes: [default]"), encoding="utf-8")
show(["validate", root])

say("\n=== C8")
root = project("c8")
say("init config has missing_markers:", "missing_markers" in config(root).read_text(encoding="utf-8"))
run(["validate", root])
with_key = root / "incoming-error.yml"
write(with_key, "version: 1\nmissing_markers: error\n")
without_key = root / "incoming-none.yml"
write(without_key, "version: 1\nscopes:\n  extra: {source_dirs: [lib], test_dirs: [tests]}\n")


def keys():
    return [l for l in config(root).read_text(encoding="utf-8").splitlines() if "missing_markers" in l]


say("-- merge a file without the key into a config without the key")
run(["config-merge", without_key, "--path", root / "requirements"])
say("lines naming missing_markers:", keys())
say("-- merge a file with error into a config without the key")
run(["config-merge", with_key, "--path", root / "requirements"])
say("lines naming missing_markers:", keys())
say("-- merge a file without the key into a config with error")
run(["config-merge", without_key, "--path", root / "requirements"])
say("lines naming missing_markers:", keys())

say("\n=== extra: scope folder given as an absolute path outside the project")
outside = project("abs-outside-files")
root = project("abs")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
write(outside / "src/a.py", marker("implements", a))
write(outside / "tests/test_a.py", marker("tests", a))
edit(config(root), "source_dirs: [src], test_dirs: [tests]", f"source_dirs: ['{(outside / 'src').as_posix()}'], test_dirs: ['{(outside / 'tests').as_posix()}']")
for mode in MODES:
    set_key(root, "strs_test_coverage_mode", mode)
    say(f"--- mode {mode}")
    show(["validate", root])
set_key(root, "strs_test_coverage_mode", "linked-swrs")
code, out = run(["trace", root, "--json"], quiet=True)
data = json.loads(out)
say("trace --json exit", code, "warnings:", data["warnings"], "| implemented:", data["implemented"], "| tested:", data["tested"])
say("trace --json holds an absolute folder:", "abs-outside-files" in out)
run(["update-coverage", root])
hits = [
    p.relative_to(root).as_posix()
    for p in (root / "requirements/tiers").rglob("*")
    if p.is_file() and ("abs-outside-files" in p.read_text(encoding="utf-8") or "Users" in p.read_text(encoding="utf-8"))
]
say("documents holding the outside folder or a home folder:", hits)
say("generated fields of", a, ":", [l for l in doc(root, a).read_text(encoding="utf-8").splitlines() if "_in_files" in l or l.startswith("- ")])
run(["generate-report", root, "--output-json", root / "report.json"], quiet=True)
say("report JSON names the outside folder:", "abs-outside-files" in (root / "report.json").read_text(encoding="utf-8"))
say("-- an absolute path inside the project is still scanned")
write(root / "src/a.py", marker("implements", a))
write(root / "tests/test_a.py", marker("tests", a))
edit(config(root), f"source_dirs: ['{(outside / 'src').as_posix()}'], test_dirs: ['{(outside / 'tests').as_posix()}']", f"source_dirs: ['{(root / 'src').as_posix()}'], test_dirs: ['{(root / 'tests').as_posix()}']")
run(["validate", root])

say("\n=== extra: (?i) id_pattern")
root = project("flags")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
b = new(root, "swrs", "Write one report", "--derives-from", strs)
write(root / "src/a.py", marker("implements", a))
write(root / "tests/test_a.py", marker("tests", a))
for pattern in ["(?i)[a-z][a-z0-9_-]*", "(?i)^[a-z][a-z0-9_-]*$", "(?x) [A-Za-z] [A-Za-z0-9_-]* # id", "(?i)(?s)[a-z][a-z0-9_-]*"]:
    edit_text = config(root).read_text(encoding="utf-8")
    import re

    edit_text = re.sub(r"(?m)^  id_pattern: .*$", lambda m: f"  id_pattern: '{pattern}'", edit_text)
    config(root).write_text(edit_text, encoding="utf-8")
    say(f"--- id_pattern {pattern!r}")
    for mode in (MODES[0], MODES[2]):
        set_key(root, "strs_test_coverage_mode", mode)
        code, out = run(["validate", root], quiet=True)
        say(f"    {mode}: exit {code}, {out.splitlines()[0]}, W006 for {[i for i in (a, b) if any(f' {i} has' in l for l in w006(out))]}, traceback={'Traceback' in out}")
