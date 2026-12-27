"""States of the host matrix, made by the CLI's own commands. Usage: python mx_setup.py <okfreq>"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

OKFREQ = sys.argv[1]
M = Path(__file__).resolve().parents[1] / "scratch" / "v3" / "mx"


def run(cwd: Path, *args: str) -> None:
    subprocess.run([OKFREQ, *args], cwd=cwd, check=True, capture_output=True)


def write(path: Path, *lines: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def new(root: Path, level: str, title: str, *extra: str) -> None:
    run(root, "new", level, title, "--path", "requirements", "--project", "demo",
        "--description", f"The {title} capability SHALL work.", *extra)


def m(verb: str, number: int, fragment: str = "") -> str:
    return f"# @{verb}_req SwRS-default-{number:03d}{fragment}"


before = M / "proj-before"
before.mkdir(parents=True)
for name in ("h1", "h2", "h3", "h4", "h5", "h6", "h7", "out8"):
    (M / name).mkdir()
run(before, "init", "requirements")
new(before, "strs", "need", "--user-need", "Users need it.")
for number in range(1, 6):
    new(before, "swrs", f"behaviour {number}", "--derives-from", "StRS-default-001")
write(before / "src/export.py", m("implements", 1), m("implements", 1), m("implements", 2), m("implements", 3), m("implements", 5))
write(before / "tests/test_a.py", m("tests", 1, "#S1"), m("tests", 1, "#S1"), m("tests", 2), m("accepts", 3, "#S2"))
write(before / "tests/test_b.py", m("tests", 1), m("tests", 3), m("tests", 5))

after = M / "proj-after"
shutil.copytree(before, after)
new(after, "swrs", "renamed", "--derives-from", "StRS-default-001")
new(after, "swrs", "merged", "--derives-from", "StRS-default-001")
write(after / "src/export.py", m("implements", 6), m("implements", 6), m("implements", 7), m("implements", 7), m("implements", 5))
write(after / "tests/test_a.py", m("tests", 6, "#S1"), m("tests", 6, "#S1"), m("tests", 7), m("accepts", 7, "#S2"))
write(after / "tests/test_b.py", m("tests", 6), m("tests", 7), m("tests", 5))
for number in range(1, 5):
    run(after, "retire", f"SwRS-default-{number:03d}", "--path", "requirements", "--reason", "renumbered", "--yes")

lost = M / "proj-lost"
shutil.copytree(after, lost)
write(lost / "tests/test_a.py", m("tests", 6, "#S1"), m("tests", 7), m("accepts", 7, "#S2"))

# H8: a path that cp1252 cannot write.
for name, file in (("proj8-before", "a\u2192b.py"), ("proj8-after", "c\u2192d.py")):
    root = M / name
    root.mkdir()
    run(root, "init", "requirements")
    new(root, "strs", "need", "--user-need", "Users need it.")
    new(root, "swrs", "behaviour", "--derives-from", "StRS-default-001")
    write(root / "src" / file, m("implements", 1))
print("states ready")
