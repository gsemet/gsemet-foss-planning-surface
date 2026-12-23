"""Copy docs/demo/ of the worktree into a scratch surface (its own git repo and bare origin).
Usage: python setup_demo.py <worktree> <data folder>. Follows docs/demo/README.md, "A live demo"."""

import shutil
import subprocess
import sys
from pathlib import Path

worktree, data = Path(sys.argv[1]), Path(sys.argv[2])
data.mkdir(parents=True)
surface, origin = data / "s", data / "o.git"
shutil.copytree(worktree / "docs" / "demo", surface)
git = ["git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com"]


def run(*args, cwd):
    subprocess.run([*git, *args], cwd=cwd, check=True, capture_output=True)


run("init", "-q", "-b", "main", cwd=surface)
run("add", "-A", cwd=surface)
run("commit", "-q", "-m", "demo", cwd=surface)
run("init", "-q", "--bare", "-b", "main", str(origin), cwd=data)
run("remote", "add", "origin", str(origin), cwd=surface)
run("push", "-q", "-u", "origin", "main", cwd=surface)
run("remote", "set-head", "origin", "main", cwd=surface)
(data / "home").mkdir()
print("demo ready")
