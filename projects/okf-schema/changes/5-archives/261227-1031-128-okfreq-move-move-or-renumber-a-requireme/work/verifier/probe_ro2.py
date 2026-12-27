"""C13 by the real flow: read-only files (attrib +R), success, held-open file, real SIGINT.

usage: python probe_ro2.py <worktree> <scratch folder>
"""

import os
import shutil
import stat
import subprocess
import sys

from probe_lib2 import CORE, ENV, PY, TMP, V, build, changed, commit, leftovers, run, say, snap

READONLY = stat.FILE_ATTRIBUTE_READONLY


def rmtree(folder):
    def writable(function, path, _):
        os.chmod(path, stat.S_IWRITE)
        function(path)

    shutil.rmtree(folder, onexc=writable)


def attributes(project):
    """The read-only attribute of every file and folder of the project."""
    return {
        p.relative_to(project).as_posix(): bool(p.stat().st_file_attributes & READONLY)
        for p in sorted(project.rglob("*"))
        if ".git" not in p.relative_to(project).parts
    }


if V.exists():
    rmtree(V)
TMP.mkdir(parents=True)
ref = V / "ref"
ref.mkdir()
subprocess.run(["git", "init", "-q", str(ref)], check=True)
run(ref, "init", "requirements", show=False)
build(ref)
(ref / "bulk.yml").write_bytes(f"{CORE}-002: export\n{CORE}-001: export\n".encode())
commit(ref)

one = ["move", f"{CORE}-001", "--scope", "export", "--path", "requirements", "--yes"]
bulk = ["move", "--from", "bulk.yml", "--path", "requirements", "--yes"]
req = "requirements/tiers"
moved = f"{req}/swrs/core/{CORE}-001.md"
results = []


def case(label, locked, args=one, expect=1, hold=None):
    say(f"\n=== {label}")
    project = V / "p"
    if project.exists():
        rmtree(project)
    shutil.copytree(ref, project)
    names = locked
    if names == "all":
        names = [p.relative_to(project).as_posix() for p in project.rglob("*")
                 if p.is_file() and ".git" not in p.relative_to(project).parts]
    for name in names:
        subprocess.run(["attrib", "+R", str(project / name)], check=True)
    say(f"read-only: {locked}")
    before, marks = snap(project), attributes(project)
    assert all(marks[n] for n in names), "attrib +R did not take"
    handle = open(project / hold, "rb") if hold else None
    try:
        code, out, err = run(project, *args)
    finally:
        if handle:
            handle.close()
    after, marks_after = snap(project), attributes(project)
    delta = changed(before, after)
    attr = sorted(n for n in set(marks) & set(marks_after) if marks[n] != marks_after[n])
    kept = leftovers()
    say(f"changed: {delta}")
    say(f"attributes changed on remaining files: {attr}")
    say(f"okfreq-move-* left in the temporary folder: {kept}; all of the temporary folder: {sorted(p.name for p in TMP.iterdir())}")
    if expect == 1:
        ok = code == 1 and "Nothing was changed.\n" in err and not delta and not attr and not kept
    else:
        ok = code == 0 and not attr and not kept and bool(delta)
    say(f"CASE {'OK' if ok else 'BAD'}")
    results.append((label, ok))
    for folder in TMP.glob("okfreq-move-*"):
        rmtree(folder)


case("source file", ["src/export.py"])
case("test file", ["tests/test_export.py"])
case("settings", ["requirements/config.yml"])
case("the moved requirement", [moved])
case("a citing requirement", [f"{req}/swrs/core/{CORE}-002.md"])
case("the parent StRS", [f"{req}/strs/core/StRS-DEMO-CORE-001.md"])
case("the log", [f"{req}/log.md"])
case("bulk, the second removal refused after the first was done", [moved], args=bulk)
case("every file of the project", "all")
case("success, nothing read-only", [], expect=0)
case("success, unrelated files read-only", ["docs/export.md", "tool.sh", ".gitignore"], expect=0)
case("success, bulk", [], args=bulk, expect=0)
case("removal refused, old file held open", [], hold=moved)

(V / "ctrlc.py").write_bytes(b"""import signal, sys
from okf_schema.okfreq import move
from okf_schema.okfreq.cli import okfreq
step, name = sys.argv.pop(1), sys.argv.pop(1)
original = getattr(move, name)
def patched(*args):
    original(*args)
    if step == "-" or args[0] == step:
        signal.raise_signal(signal.SIGINT)
setattr(move, name, patched)
okfreq()
""")
say("\n=== real SIGINT after a step")
for step, name in [("settings", "_write"), ("new", "_create"), ("requirement", "_write"), ("source", "_write"),
                   ("-", "_remove"), ("log", "_write"), ("mapping", "_create"), ("projection", "_write")]:
    project = V / "p"
    rmtree(project)
    shutil.copytree(ref, project)
    before = snap(project)
    done = subprocess.run([PY, str(V / "ctrlc.py"), step, name, *one], cwd=project, env=ENV, capture_output=True)
    delta, kept = changed(before, snap(project)), leftovers()
    err = done.stderr.decode().replace("\r\n", "\n")
    ok = done.returncode == 1 and "Interrupted.\nNothing was changed.\n" in err and not delta and not kept
    if step == "projection" and done.returncode == 0:
        say(f"SIGINT after {name} {step}: not reached (no projection written), exit 0")
        continue
    say(f"SIGINT after {name} {step}: exit {done.returncode}, stderr {err!r}, changed {delta}, temp {kept} -> {'OK' if ok else 'BAD'}")
    results.append((f"SIGINT {name} {step}", ok))

say(f"\n{len(results)} cases, {sum(not ok for _, ok in results)} bad: {[n for n, ok in results if not ok]}")
