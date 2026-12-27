"""C16, C17, C28: faults injected in the real command, and a process really killed half way."""

from __future__ import annotations

import re
import subprocess

from probe_common import *  # noqa: F403

C = "SwRS-DEMO-CORE-{:03d}".format
INJECT = [str(PYTHON), "-B", str(Path(__file__).with_name("inject.py"))]
BASE = ("purge", "--path", "requirements", "--yes")


def build(name: str) -> Path:
    """Chain A=002 -> B=001 -> C=003: the natural order deletes B first."""
    p = new_project(f"{name}/base")
    write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
    write_req(p, C(1), "superseded", f"superseded_by: ../core/{C(3)}.md\n")
    write_req(p, C(2), "superseded", f"superseded_by: ../core/{C(1)}.md\n")
    write_req(p, C(3))
    (p / "src").mkdir()
    (p / "src/a.py").write_text(f"# @implements_req {C(3)}\n", encoding="utf-8")
    ok(p, "update-coverage", "requirements")
    ok(p, "lint", "requirements")
    return p


base = build("c16")
for fault, label in (("settings", "settings"), ("mapping", "mapping"), ("requirement", "requirement"),
                     ("log", "log"), ("deletion", "deletion"), ("check", "failed trace check"),
                     ("left", "a purged ID left in the bundle"), ("ctrl-c", "Ctrl-C")):
    say(f"\n== C16 fault: {label}")
    p = copy(base, "c16/run")
    tmp = fresh("c16/tmp")
    before = snapshot(p)
    result = run(p, fault, *BASE, cmd=INJECT, env={"TEMP": str(tmp), "TMP": str(tmp)})
    check(f"C16 {label}: exit 1, no report, says nothing was changed",
          result.returncode == 1 and not result.stdout and result.stderr.rstrip().endswith("Nothing was changed."),
          result.stderr)
    check(f"C16 {label}: project unchanged byte for byte, folders too", snapshot(p) == before,
          str(difference(before, snapshot(p))))
    check(f"C16 {label}: no temporary file left", not list(tmp.iterdir()), str(list(tmp.iterdir())))

say("\n== C16 control: the same command without a fault succeeds")
p = copy(base, "c16/run")
result = run(p, "none", *BASE, cmd=INJECT)
check("C16 control", result.returncode == 0, result.stderr)

say("\n== C16 a file cannot be put back either")
p = copy(base, "c16/run")
tmp = fresh("c16/tmp")
before = snapshot(p)
config = (p / "requirements/config.yml").read_bytes()
result = run(p, "putback", *BASE, cmd=INJECT, env={"TEMP": str(tmp), "TMP": str(tmp)})
found = re.search(r"Restore (requirements/config\.yml) from (.+)", result.stderr)
check("C16 the message names the file and its copy", result.returncode == 1 and found is not None
      and "Nothing was changed." not in result.stderr, result.stderr)
check("C16 the named copy holds the former bytes", found is not None and Path(found[2].strip()).read_bytes() == config)
check("C16 every other file is back", difference(before, snapshot(p)) == {"added": [], "removed": [], "changed": ["requirements/config.yml"]},
      str(difference(before, snapshot(p))))

say("\n== C17 what is on disk at the first deletion")
p = copy(base, "c16/run")
result = run(p, "order", *BASE, cmd=INJECT)
head = result.stderr.split("deleted ")[0]
check("C17 retired_ids and the mapping file are on disk before the first deletion",
      result.returncode == 0 and C(1) in head and C(2) in head and "purge-" in head and f"'{C(1)}: {C(3)}'" in head,
      head)

say("\n== C17/C28 a killed run, then a second run")
p = copy(base, "c28-killed/run")
tmp = fresh("c28-killed/tmp")
result = run(p, "kill", *BASE, cmd=INJECT, env={"TEMP": str(tmp), "TMP": str(tmp)})
check("C28 the killed state: B's file deleted, A's still there",
      result.returncode == 9 and not exists(p, C(1)) and exists(p, C(2)))
config = (p / "requirements/config.yml").read_text("utf-8")
block = config.split("retired_ids:")[1].split("wording:")[0]
first = sorted((p / "requirements/mappings").glob("*.yml"))
say(f"retired_ids:{block}first mapping file:\n{first[0].read_text('utf-8')}")
check("C28 A and B in retired_ids, first mapping written", C(1) in block and C(2) in block and len(first) == 1)
first_bytes = first[0].read_bytes()
killed = copy(p, "c28-killed/state")
before = snapshot(p)
result = run(p, "purge", "--path", "requirements")
check("C28 preview shows A as (superseded, no replacement in force), unchanged",
      result.returncode == 0 and f"  {C(2)} (superseded, no replacement in force): " in result.stdout
      and snapshot(p) == before, result.stderr)
result = run(p, *BASE)
mappings = sorted((p / "requirements/mappings").glob("*.yml"))
second = [m for m in mappings if m != first[0]]
say(f"second mapping file {second[0].name}:\n{second[0].read_text('utf-8')}")
check("C28/C17 the second run exits 0 and deletes A", result.returncode == 0 and not exists(p, C(2)) and exists(p, C(3)))
check("C28 its mapping file holds only A: null", len(second) == 1 and second[0].read_text("utf-8") == f"{C(2)}: null\n")
check("C28 the first mapping file is unchanged", first[0].read_bytes() == first_bytes)
config2 = (p / "requirements/config.yml").read_text("utf-8")
check("C17 an ID already in retired_ids is not added twice", config2.count(C(2)) == 1 and config2.count(C(1)) == 1)
ok(p, "update-coverage", "requirements")
ok(p, "lint", "requirements")
result = run(p, "validate", "requirements")
check("C28 the finished bundle validates", result.returncode == 0)

say("\n== C28 B's ID not in retired_ids: refused")
p = copy(killed, "c28-killed/not-retired")
path = p / "requirements/config.yml"
text = path.read_text("utf-8")
line = next(l for l in text.splitlines(True) if C(1) in l)
path.write_text(text.replace(line, line.replace(C(1) + ", ", "").replace(f"- {C(1)}\n", ""), 1), encoding="utf-8")
say("retired_ids:" + path.read_text("utf-8").split("retired_ids:")[1].split("wording:")[0])
check("C28 setup: B removed", C(1) not in path.read_text("utf-8"))
before = snapshot(p)
for args in (("purge", "--path", "requirements"), BASE):
    result = run(p, *args)
    check("C28 refused with the message of section 6, unchanged", result.returncode == 1 and snapshot(p) == before
          and result.stderr == f"Error: {C(2)} is superseded, but superseded_by names no requirement: correct it first (okfreq validate).\n",
          result.stderr)
save("failures.log")
