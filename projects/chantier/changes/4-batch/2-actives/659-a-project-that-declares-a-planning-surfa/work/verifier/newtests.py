"""CR-659: the new test file, at the head and against the base's code (no other test is run).

Run with the head worktree's environment:
  uv run --locked --group dev --project <W> python -I newtests.py <scratch> <W> <base worktree>
The base run puts the base's `src` first on PYTHONPATH and runs the head's test file from the
base worktree's tests folder (so the base's conftest and helpers are used). Removes the copies.
"""

from __future__ import annotations

import getpass
import os
import re
import subprocess
import sys
from pathlib import Path

S, W, B = (Path(a).resolve() for a in sys.argv[1:4])
CLI = Path("skills/chantier/scripts/cli")
NAME = "test_declared_surface.py"
IMPORT = "from chantier.commands.declared_surface import declared_surface\n"


def clean(text: str) -> str:
    for path, name in ((S, "S"), (W, "W"), (B, "B"), (Path.home(), "~")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), name, text, flags=re.I)
    for word in {getpass.getuser(), Path.home().name}:
        text = re.sub(re.escape(word), "<user>", text, flags=re.I)
    return text


def run(tree: Path, file: Path, label: str) -> None:
    env = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER_")}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONPATH=str(tree / CLI / "src"))
    served = subprocess.run(
        [sys.executable, "-c", "import chantier; print(chantier.__file__)"],
        cwd=tree, env=env, capture_output=True, text=True,
    ).stdout.strip()
    got = subprocess.run(
        [sys.executable, "-m", "pytest", str(file), "-q", "-p", "no:cacheprovider", "--tb=line",
         "--rootdir", str(tree), "-c", str(tree / "pyproject.toml")],
        cwd=tree, env=env, capture_output=True, encoding="utf-8", errors="replace",
    )
    print(f"\n=== {label}")
    print(clean(f"chantier imported from: {served}"))
    print(f"exit {got.returncode}")
    for line in (got.stdout + got.stderr).splitlines()[-24:]:
        print("  " + clean(line)[:200])


source = (W / CLI / "tests" / NAME).read_text("utf-8")
target = B / CLI / "tests" / NAME
assert not target.exists(), "the base already has the file"
run(W, W / CLI / "tests" / NAME, "head 7851dd1: the new file")
target.write_text(source, encoding="utf-8", newline="\n")
run(B, target, "base 1c95153: the new file as it is")
behaviour = source.replace(IMPORT, "").split("def test_the_reader_finds")[0]
target.write_text(behaviour, encoding="utf-8", newline="\n")
run(B, target, "base 1c95153: the same without the import of the new module and its reader test")
target.unlink()
