"""Print the outcome of the commands that must not change: same_commands.py SRC BUNDLES WORK.

Each command runs on a fresh copy of each mode's ``after`` project; a command that writes
is followed by a digest of the tree. Paths of the copy are replaced by ``<P>``.
"""

from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])

from click.testing import CliRunner  # noqa: E402

from okf_schema.okfreq.cli import okfreq  # noqa: E402

bundles, work = Path(sys.argv[2]), Path(sys.argv[3])
COMMANDS = (
    ("validate",), ("lint",), ("lint", "--check"), ("trace",), ("status",), ("graph",),
    ("update-coverage", "--check"), ("update-coverage", "--diff"), ("update-coverage",),
    ("purge",),
)


def digest(project: Path) -> str:
    total = hashlib.sha256()
    for path in sorted(p for p in project.rglob("*") if p.is_file()):
        total.update(path.relative_to(project).as_posix().encode())
        total.update(path.read_bytes())
    return total.hexdigest()[:16]


for mode in ("linked", "validation", "acceptance"):
    for command in COMMANDS:
        project = work / "copy"
        shutil.rmtree(project, ignore_errors=True)
        shutil.copytree(bundles / mode / "after", project)
        bundle = str(project / ".agents" / "requirements")
        name, *options = command
        result = CliRunner().invoke(okfreq, [name, bundle, *options])
        if "No such" in result.output or result.exit_code == 2:
            result = CliRunner().invoke(okfreq, [name, *options, "--path", bundle])
        text = result.output.replace(str(project), "<P>")
        print(f"## {mode} {' '.join(command)} exit={result.exit_code} tree={digest(project)}")
        print(text.rstrip())
        if result.exception and not isinstance(result.exception, SystemExit):
            print("EXCEPTION", type(result.exception).__name__, result.exception)
    shutil.rmtree(work / "copy", ignore_errors=True)
