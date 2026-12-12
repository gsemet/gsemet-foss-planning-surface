"""Run the totals test on a scratch copy of the tree, as it is and with one topic page grown to
one byte past the topics figure; the copy is removed at the end.

usage: <venv python> -B scratch_run.py <checkout> <scratch folder>
"""

import shutil
import subprocess
import sys
from pathlib import Path

checkout, copy = Path(sys.argv[1]), Path(sys.argv[2]) / "copy"
tracked = subprocess.run(
    ["git", "-C", str(checkout), "ls-files", "-z", "--", "pyproject.toml", "skills/chantier"],
    check=True,
    capture_output=True,
).stdout.decode()
for name in filter(None, tracked.split("\0")):
    (copy / name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(checkout / name, copy / name)

topics = copy / "skills/chantier/references/topics"
test = copy / "skills/chantier/scripts/cli/tests/test_help_topics.py"


def run(label: str) -> None:
    done = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", str(test),
         "-k", "totals", "--tb=short"],
        cwd=copy,
        capture_output=True,
        text=True,
    )
    lines = [x for x in done.stdout.splitlines() if "references" in x or " in " in x]
    print(f"== {label}: exit {done.returncode}", *lines, sep="\n")


def size() -> int:
    return sum(len(p.read_bytes().replace(b"\r\n", b"\n")) for p in topics.rglob("*") if p.is_file())


try:
    run("the copy as it is")
    figure = (size() + 99) // 100 * 100
    grown = figure + 1 - size()
    with (topics / "lease.md").open("ab") as page:
        page.write(b"x" * grown)
    run(f"topics/lease.md grown by {grown} bytes, one past the topics figure {figure}")
finally:
    shutil.rmtree(copy)
