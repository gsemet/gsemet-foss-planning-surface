"""Run the head's test_live_link.py over the base's code.

usage: base_live_link.py <worktree> <empty folder>
"""

import io
import os
import subprocess
import sys
import tarfile
from pathlib import Path

BASE = "19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41"
HEAD = "ea66ce23feb8bda8177583ef0dc48b1ea2631b16"
TEST = "skills/chantier/scripts/cli/tests/test_live_link.py"

tree, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=False)


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(tree), *args], check=True, capture_output=True).stdout


with tarfile.open(fileobj=io.BytesIO(git("archive", BASE, "--", ".", ":(exclude)evals"))) as tar:
    tar.extractall(out, filter="data")
(out / TEST).write_bytes(git("show", f"{HEAD}:{TEST}"))

src = out / "skills/chantier/scripts/cli/src"
env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
env["PYTHONPATH"] = str(src)
env["PYTHONDONTWRITEBYTECODE"] = "1"
python = tree / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

where = subprocess.run(
    [str(python), "-c", "import chantier; print(chantier.__file__)"],
    cwd=out, env=env, check=True, capture_output=True, text=True,
).stdout.strip()
print("chantier is the base copy's:", Path(where).resolve().is_relative_to(out.resolve()))

run = subprocess.run(
    [str(python), "-m", "pytest", "-p", "no:cacheprovider", "-q", "--tb=short", TEST],
    cwd=out, env=env, capture_output=True, text=True,
)
lines = run.stdout.splitlines()
print("\n".join([line for line in lines if line.startswith("E ")][:3] + lines[-4:]))
print("exit", run.returncode)
