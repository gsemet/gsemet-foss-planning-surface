"""Verifier's probe helper: one chantier call as a named session on the THROWAWAY surface only.

usage: run.py <session> <tree> <project> <chantier args...>
  <tree>     "head" (the CR's worktree) or a path to another checkout (the detached base)
  <project>  the throwaway project folder name (demo), or "-" for none
  args       chantier's arguments; the single argument "@<command line>" runs that printed
             command line as printed (the CLI's own `watch (no seat)` command).
Every call runs in the throwaway surface (work/scratch/verifier/v/s), with the config home in
the scratch folder, so no profile, board or watcher of the user is reached.
"""

from __future__ import annotations

import os
import shlex
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
BASE = WORK / "scratch" / "verifier"
SURFACE = BASE / "v" / "s"
HEAD = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-618")


def env_of(session: str) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "VIRTUAL_ENV", "PYTHON"))
    }
    env["CHANTIER_HOST"] = "claude"
    env["CLAUDE_CODE_ENTRYPOINT"] = "cli"
    env["CLAUDE_CODE_SESSION_ID"] = session
    env["CHANTIER_CONFIG_HOME"] = str(BASE / "cfg")
    env["CHANTIER_WRITER_TEST_TIMES"] = "1:1:3:2:60"
    env["CHANTIER_HUB_TEST_TIMES"] = "1:4"
    return env


def main() -> int:
    session, tree, project, *args = sys.argv[1:]
    root = HEAD if tree == "head" else Path(tree)
    if args and args[0].startswith("@"):
        argv = shlex.split(args[0][1:])
    else:
        flag = [] if project == "-" else ["--project", project]
        skill = root / "skills" / "chantier"
        argv = ["uvx", "--from", str(root), "chantier", "--skill", str(skill), *flag, *args]
    return subprocess.run(argv, cwd=SURFACE, env=env_of(session)).returncode


if __name__ == "__main__":
    sys.exit(main())
