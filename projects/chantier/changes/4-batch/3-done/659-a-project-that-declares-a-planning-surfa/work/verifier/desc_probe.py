"""Proof of the description's three limitation claims, on throwaway repositories."""

import shutil
import stat
import subprocess
import sys
from pathlib import Path

from chantier.commands import declared_surface as d
from chantier.core.repo import Repo


def sh(*args: str, cwd: Path) -> None:
    subprocess.run(args, cwd=cwd, check=True, capture_output=True)


def drop(folder: Path) -> None:
    def writable(fn, path, _exc):
        Path(path).chmod(stat.S_IWRITE)
        fn(path)

    shutil.rmtree(folder, onexc=writable)


scratch = Path(sys.argv[1]).resolve() / "desc"
scratch.mkdir()
project, surface = scratch / "p", scratch / "s"
for folder in (project, surface):
    folder.mkdir()
    sh("git", "init", "-q", cwd=folder)
(surface / "projects" / "demo").mkdir(parents=True)
(surface / "projects" / "demo" / "keep").write_text("x", encoding="utf-8")
sh("git", "add", "-A", cwd=surface)
sh("git", "-c", "user.name=p", "-c", "user.email=p@example.invalid", "commit", "-qm", "x", cwd=surface)
sh("git", "remote", "add", "origin", "git@github.com:acme/surface.git", cwd=surface)
sh("git", "worktree", "add", "-q", "--detach", str(scratch / "s-wt"), cwd=surface)
(project / "AGENTS.md").write_text(
    "## chantier\n\n- planning: https://github.com/acme/surface, projects/demo.\n", encoding="utf-8"
)
repo = Repo(project, project / ".git", {})
found = d.declared_surface(repo)
print("source:", Path(d.__file__).parts[-7:])
print("period: name read =", repr(found.name))
clones = d._clones(repo, found._replace(name="demo"))
print("linked worktree: offered =", [c.relative_to(scratch).as_posix() for c in clones])
drop(scratch)
