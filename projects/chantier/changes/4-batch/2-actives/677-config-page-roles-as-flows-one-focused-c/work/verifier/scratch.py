"""Verifier's scratch helper for CR-677. Every path is derived from this file's place.

    scratch.py make              a fresh copy of the head's demo surface, its own git repository
    scratch.py cli <args...>     the head's chantier CLI on the scratch project shop-api
    scratch.py board             the head's board on the scratch surface (foreground; run it in the
                                 background and stop it with board.stop)
"""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

CR = Path(__file__).resolve().parents[2]
SCRATCH = CR / "work" / "scratch"
SURFACE = SCRATCH / "s"
ORIGIN = SCRATCH / "o.git"
HOME = SCRATCH / "h"
HEAD = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-677")
PROJECT = SURFACE / "projects" / "shop-api"

PROJECT_YAML = """# The demo project's agents: the coder runs on another Copilot model than its default.
# verifier: this comment must survive every save
specifying:
  parallel: 3   # kept: the verifier's own limit
hosts:
  copilot:
    roles:
      coder:
        model: gpt-6.1-terra   # kept: an inline comment
"""


def env() -> dict[str, str]:
    held = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV" and not k.startswith("CHANTIER_")}
    (HOME / "none").mkdir(parents=True, exist_ok=True)
    return held | {
        "HOME": str(HOME),
        "USERPROFILE": str(HOME),
        "CHANTIER_ROOT": str(SURFACE),
        "CHANTIER_CONFIG_HOME": str(HOME / "cfg"),
        "CHANTIER_CLAUDE_PROJECTS": str(HOME / "none"),
        "CHANTIER_T3CODE_DATA": str(HOME / "none"),
        "UV_CACHE_DIR": os.environ.get("UV_CACHE_DIR")
        or str(Path(os.environ["LOCALAPPDATA"]) / "uv" / "cache"),
        "UV_PYTHON_INSTALL_DIR": os.environ.get("UV_PYTHON_INSTALL_DIR")
        or str(Path.home() / "scoop" / "persist" / "uv" / "python" / "versions"),
        "PYTHONUTF8": "1",
    }


def git(*args: str, cwd: Path) -> None:
    base = ["git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com"]
    subprocess.run([*base, *args], cwd=cwd, check=True, capture_output=True)


def _writable(func, path, _exc) -> None:
    os.chmod(path, stat.S_IWRITE)
    func(path)


def make() -> None:
    for gone in (SURFACE, ORIGIN, HOME):
        if gone.exists():
            shutil.rmtree(gone, onexc=_writable)
    shutil.copytree(HEAD / "docs" / "demo", SURFACE)
    (PROJECT / "chantier.yaml").write_bytes(PROJECT_YAML.encode())
    clone = PROJECT / ".repo"
    clone.mkdir()
    (clone / "chantier.yaml").write_text(
        "hosts:\n  copilot:\n    roles:\n      debugger:\n        model: gpt-6.1-terra\n", encoding="utf-8"
    )
    git("init", "-q", "-b", "main", cwd=SURFACE)
    git("add", "-A", cwd=SURFACE)
    git("commit", "-q", "-m", "demo", cwd=SURFACE)
    git("init", "-q", "--bare", "-b", "main", str(ORIGIN), cwd=SCRATCH)
    git("remote", "add", "origin", str(ORIGIN), cwd=SURFACE)
    git("push", "-q", "-u", "origin", "main", cwd=SURFACE)
    git("remote", "set-head", "origin", "main", cwd=SURFACE)
    HOME.mkdir(exist_ok=True)
    print("made", SURFACE.name)


PLAIN = SCRATCH / "r"


def plain_env() -> dict[str, str]:
    return {k: v for k, v in env().items() if k != "CHANTIER_ROOT"} | {
        "CHANTIER_CONFIG_HOME": str(HOME / "cfg-plain")
    }


def plain_make() -> None:
    """A repository with its own .agents/changes/ and no planning surface."""
    if PLAIN.exists():
        shutil.rmtree(PLAIN, onexc=_writable)
    PLAIN.mkdir(parents=True)
    git("init", "-q", "-b", "main", cwd=PLAIN)
    (PLAIN / "AGENTS.md").write_text("# plain\n", encoding="utf-8")
    (PLAIN / "chantier.yaml").write_text("specifying:\n  parallel: 2\n", encoding="utf-8")
    git("add", "-A", cwd=PLAIN)
    git("commit", "-q", "-m", "plain", cwd=PLAIN)


def main() -> int:
    what, rest = sys.argv[1], sys.argv[2:]
    if what == "make":
        make()
        return 0
    run = ["uv", "run", "--locked", "--project", str(HEAD), "chantier"]
    if what == "plain-make":
        plain_make()
        return subprocess.run([*run, "init"], cwd=PLAIN, env=plain_env()).returncode
    if what == "plain-board":
        cmd = [*run, "board", "--host", "127.0.0.1", "--port", "0", "--stop-idle"]
        return subprocess.run(cmd, cwd=PLAIN, env=plain_env()).returncode
    if what == "cli":
        return subprocess.run([*run, "--project", str(PROJECT), *rest], cwd=SURFACE, env=env()).returncode
    if what == "patched":
        inner = ["uv", "run", "--locked", "--project", str(HEAD), "python", str(Path(__file__).parent / "patched.py")]
        return subprocess.run([*inner, "--project", str(PROJECT), *rest], cwd=SURFACE, env=env()).returncode
    if what == "board":
        cmd = [*run, "board", "--host", "127.0.0.1", "--port", "0", "--stop-idle", *rest]
        return subprocess.run(cmd, cwd=SURFACE, env=env()).returncode
    raise SystemExit("unknown")


if __name__ == "__main__":
    sys.exit(main())
