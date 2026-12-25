"""Make a scratch planning surface (its own git repository, a local bare origin) from the demo of the
worktree, with a made-up hand-written root chantier.yaml. `python setup.py <name>`."""

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch"
WORKTREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-685")

ROOT_FILE = """# The team's planning surface.
surface:
  slots: 4  # all projects together

# The machines that can run Drivers.
environments:
  # the desk one
  - name: Workstation
    main: yes
    tags: [linux, fast]
    slots: 3

  # carried in a bag
  - name: Laptop
    tags: [mac]
    slots: 1
    about: often closed in the evening
  - name: Spare
    slots: 2
# end of the machines

batch:
  slots: 3  # per batch
"""


def unlock(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def git(cwd, *args):
    subprocess.run(
        ["git", "-c", "core.autocrlf=false", "-c", "user.name=demo",
         "-c", "user.email=demo@example.com", *args],
        cwd=cwd, check=True, capture_output=True,
    )


def main():
    name = sys.argv[1]
    base = SCRATCH / name
    if base.exists():
        shutil.rmtree(base, onexc=unlock)
    surface = base / "s"
    shutil.copytree(WORKTREE / "docs" / "demo", surface)
    (surface / "chantier.yaml").write_bytes(ROOT_FILE.encode("utf-8"))
    (base / "home" / "t").mkdir(parents=True)
    git(surface, "init", "-q", "-b", "main")
    git(surface, "add", "-A")
    git(surface, "commit", "-q", "-m", "demo")
    origin = base / "o.git"
    git(base, "init", "-q", "--bare", "-b", "main", str(origin))
    git(surface, "remote", "add", "origin", str(origin))
    git(surface, "push", "-q", "-u", "origin", "main")
    git(surface, "remote", "set-head", "origin", "main")
    print("made", name)


main()
