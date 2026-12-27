"""The merged result: marker_counts beside what the new base (661a085) added.

Usage: python probe_merged.py <worktree> <clone>
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

WT = Path(sys.argv[1])
CLONE = Path(sys.argv[2]).as_posix()
WORK = Path(__file__).resolve().parents[1]
S = WORK / "scratch" / "v3" / "merged2"
HEAD = [str(WT / ".venv/Scripts/okfreq.exe")]
BASE = ["uvx", "--python", "3.12", "--from", f"git+file:///{CLONE}@661a085", "okfreq"]
LOG: list[str] = []
FAILS: list[str] = []


def clean(text: str) -> str:
    for path, name in ((WORK / "scratch", "<scratch>"), (WT, "<worktree>"), (Path.home(), "<home>")):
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
        say(f"{'head' if tool is HEAD else '661a085'}$ okfreq {' '.join(args)}")
        if proc.out:
            say(proc.out.rstrip("\n"))
        if proc.err:
            say("[stderr] " + proc.err.rstrip("\n"))
        say(f"[exit {proc.returncode}]")
    return proc


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


root = S / "proj"
root.mkdir(parents=True)
subprocess.run(["git", "init", "-q", str(root)], check=True)
assert run(root, "init", "requirements", show=False).returncode == 0
common = ["--path", "requirements", "--project", "demo", "--description"]
assert run(root, "new", "strs", "Need", *common, "The need capability SHALL work.",
           "--user-need", "Users need it.", show=False).returncode == 0
for number in (1, 2):
    assert run(root, "new", "swrs", f"Behaviour {number}", *common,
               f"The behaviour {number} capability SHALL work.",
               "--derives-from", "StRS-default-001", "--lifecycle", "proposed", show=False).returncode == 0
outside = S / "outside"
write(outside / "test_out.py", "# @tests_req SwRS-default-001\n# @tests_req SwRS-default-002\n")
config = root / "requirements/config.yml"
text = config.read_text(encoding="utf-8")
line = "  default: {source_dirs: [src], test_dirs: [tests]}"
assert line in text, text
write(config, text.replace(line, line + f"\n  away: {{source_dirs: [], test_dirs: ['{outside.as_posix()}']}}"))
write(root / "src/a.py", "# @implements_req SwRS-default-001\n# @implements_req SwRS-default-001\n")
write(root / "tests/test_a.py", "# @tests_req SwRS-default-001#S1\n")

say("M1: trace --json with a SwRS without marker and a test folder outside the project (both CR-127)")
new = run(root, "trace", "requirements", "--json")
old = run(root, "trace", "requirements", "--json", tool=BASE, show=False)
data = json.loads(new.out)
say(f"keys at head: {list(data)}")
say(f"keys at 661a085: {list(json.loads(old.out))}")
stripped = dict(data)
counts = stripped.pop("marker_counts")
check("head minus marker_counts == 661a085 stdout, text and key order", json.dumps(stripped, indent=2) + "\n" == old.out)
check("marker_counts is the last key", list(data)[-1] == "marker_counts")
check("the outside folder is warned and its markers are not counted",
      any("outside the project is not scanned" in w for w in data["warnings"])
      and counts["SwRS-default-001"]["tests"]["files"] == {"tests/test_a.py": 1}
      and counts["SwRS-default-002"]["tests"]["files"] == {}, data["warnings"])
check("the unmarked SwRS is listed in marker_counts", "SwRS-default-002" in counts)
(root / "before.json").write_bytes(new.stdout)

say("\nM2: validate reports W006 beside it, then an error at missing_markers: error")
v = run(root, "validate", "requirements")
check("W006 names the unmarked SwRS", "W006" in v.out + v.err and "SwRS-default-002" in v.out + v.err and v.returncode == 0)
write(config, config.read_text(encoding="utf-8") + "\nmissing_markers: error\n")
v = run(root, "validate", "requirements")
check("missing_markers: error makes it fail", v.returncode != 0)
again = run(root, "trace", "requirements", "--json", show=False)
say(f"trace --json at missing_markers: error: exit {again.returncode}, same stdout as before: {again.out == new.out}")
check("trace --json unchanged at missing_markers: error", again.returncode == 0 and again.out == new.out)

say("\nM3: trace-compare on those traces; one repeated marker removed")
write(root / "src/a.py", "# @implements_req SwRS-default-001\n")
after = run(root, "trace", "requirements", "--json", show=False)
(root / "after.json").write_bytes(after.stdout)
write(root / "e.yml", "{}\n")
p = run(root, "trace-compare", "before.json", "before.json", "--mapping", "e.yml")
check("same trace is OK", p.returncode == 0 and p.out.startswith("OK: 3 requirements before, 3 after, 0 mapped;"))
p = run(root, "trace-compare", "before.json", "after.json", "--mapping", "e.yml")
check("removed marker is reported",
      p.returncode == 1 and p.out == "SwRS-default-001: implements: 2 markers before, 1 after\n1 difference in 1 requirement.\n")

say("\nM4: this repository's bundle")
repo_old = run(WT, "trace", "requirements", "--json", tool=BASE, show=False)
repo_new = run(WT, "trace", "requirements", "--json", show=False)
stripped = json.loads(repo_new.out)
stripped.pop("marker_counts")
check("repository bundle: head minus marker_counts == 661a085", json.dumps(stripped, indent=2) + "\n" == repo_old.out)
say(f"warnings on this repository: {stripped['warnings']}")

(WORK / "verifier/evidence/v7-merged-result.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
print(f"FAILS: {len(FAILS)}")
for item in FAILS:
    print(" -", item)
