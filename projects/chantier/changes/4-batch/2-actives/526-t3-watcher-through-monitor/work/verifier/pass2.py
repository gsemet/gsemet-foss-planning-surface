"""Description pass at 051ad38: only what new or changed statements of the description need.

1. The new or changed test cases that guard unchanged behaviour, run on the base's code.
2. A way (and, at base, a row) whose `means` is a string; the shipped-files test on such a file.

Usage: pass2.py <head worktree> <scratch dir> <evidence dir>
"""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

BASE = "f2035acc62817e1493614558232ac25e625118bc"
HEAD = "051ad381e35cfb28befa8cd6fa4b84b5fd3ce231"
CLI = "skills/chantier/scripts/cli"

head, scratch, evidence = (Path(a).resolve() for a in sys.argv[1:4])
py = head / ".venv" / "Scripts" / "python.exe"


def extract(sha: str, to: Path) -> Path:
    tar = subprocess.run(
        ["git", "-C", str(head), "archive", "--format=tar", sha], capture_output=True, check=True
    ).stdout
    to.mkdir(parents=True)
    skipped = 0
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        for m in t.getmembers():
            if "/clients/web" in m.name or m.name.startswith(("docs/release-notes", "evals/")):
                skipped += 1
                continue
            t.extract(m, to, filter="data")
    print(f"extracted {sha[:7]} into {to.name} ({skipped} web, eval and release-note members left out)")
    return to


def env(tree: Path, **more: str) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER")}
    e.update(PYTHONPATH=str(tree / CLI / "src"), PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", **more)
    return e


def run(label: str, args: list[str], tree: Path, out: list[str], **more: str) -> None:
    p = subprocess.run(
        [str(py), *args], cwd=tree, env=env(tree, **more), capture_output=True, text=True,
        encoding="utf-8",
    )
    text = (p.stdout + p.stderr).replace(str(scratch), "<scratch>")
    text = text.replace(scratch.as_posix(), "<scratch>")
    out.append(f"$ [{label}] python {' '.join(args)}\n{text.rstrip()}\nexit {p.returncode}\n")


base = extract(BASE, scratch / "b2")

# 1. guard cases on the base's code
for name in ("test_brief_bytes.py", "test_watch_stream.py", "test_watcher_autostart.py"):
    shutil.copy2(head / CLI / "tests" / name, base / CLI / "tests" / name)
out = [f"base code {BASE} with the test files of head {HEAD}\n"]
run("base", ["-c", "import chantier,pathlib;print(pathlib.Path(chantier.__file__).as_posix())"], base, out)
tests = f"{CLI}/tests"
run(
    "base",
    [
        "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rA",
        f"{tests}/test_watch_stream.py::test_a_streaming_watcher_keeps_stream_in_its_commands_on_any_host[claude- --stream]",
        f"{tests}/test_watcher_autostart.py::test_the_watcher_command_streams_on_claude_code_only[t3code-False]",
        f"{tests}/test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[chief-of-staff]",
        f"{tests}/test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[foreman]",
    ],
    base,
    out,
)
log = "\n".join(out)
log = "\n".join(l for l in log.splitlines() if not l.startswith("brief-bytes "))
(evidence / "pass2-guards-on-base.log").write_text(log + "\n", encoding="utf-8", newline="\n")
print(log)

# 2. string `means`
head_tree = extract(HEAD, scratch / "h2")
out = []


def skill_copy(tree: Path, name: str, change) -> Path:
    to = scratch / name
    shutil.copytree(tree / "skills/chantier/references/hosts", to / "references" / "hosts")
    path = to / "references" / "hosts" / "t3code.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    change(next(r for r in data["rows"] if r["capability"] == "run-watcher"))
    path.write_text(json.dumps(data), encoding="utf-8")
    return to


def way(value):
    def change(row):
        row["ways"][1]["means"] = value

    return change


def row_means(row):
    row["means"] = "do it"
    row.pop("ways", None)


cases = [
    ("head: way 2 means is the string 'do it'", head_tree, "s1", way("do it")),
    ("head: way 2 means has 5 lines", head_tree, "s2", way(["a", "b", "c", "d", "e"])),
    ("head: way 2 means is empty", head_tree, "s3", way([])),
    ("base: the row's means is the string 'do it'", base, "s4", row_means),
    ("head: the row's means is the string 'do it'", head_tree, "s5", row_means),
]
for label, tree, name, change in cases:
    skill = skill_copy(tree, name, change)
    run(label, ["-m", "chantier", "--skill", str(skill), "host", "run-watcher"], tree, out,
        CHANTIER_HOST="t3code")

shipped = head_tree / "skills/chantier/references/hosts/t3code.json"
data = json.loads(shipped.read_text(encoding="utf-8"))
next(r for r in data["rows"] if r["capability"] == "run-watcher")["ways"][1]["means"] = "do it all"
shipped.write_text(json.dumps(data, indent=2), encoding="utf-8")
run(
    "head copy, shipped t3code.json: way 2 means a string",
    ["-m", "pytest", "-q", "-p", "no:cacheprovider", "--tb=line",
     f"{tests}/test_host_rows.py::test_every_way_has_a_tool_its_means_and_a_mark[t3code]"],
    head_tree,
    out,
)
log = "\n".join(out)
(evidence / "pass2-string-means.log").write_text(log + "\n", encoding="utf-8", newline="\n")
print(log)

for name in ("b2", "h2", "s1", "s2", "s3", "s4", "s5"):
    shutil.rmtree(scratch / name)
print("scratch left:", sorted(p.name for p in scratch.iterdir()))
