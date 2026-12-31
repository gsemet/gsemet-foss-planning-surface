"""Run the real CLI of the base or the head checkout on a scratch project with a clean environment.

usage: python -I flow.py <base|head> <session-id> <command> [args...]
       python -I flow.py transcript <session-id> <calls> [first-user-text]

Every path is under the CR's work/scratch/. Nothing of the live surface is read.
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

VERIFIER = Path(__file__).resolve().parent
SCRATCH = VERIFIER.parent / "scratch"
HEAD = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-38-CR-706")
BASE = SCRATCH / "b"
PROJ = SCRATCH / "p"
PROJECTS = SCRATCH / "cp"
PYTHON = HEAD / ".venv" / "Scripts" / "python.exe"


def environment(checkout: Path, session: str) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("CHANTIER_", "CLAUDE", "T3CODE", "PYTHON", "VIRTUAL_ENV"))
    }
    home = SCRATCH / "h"
    home.mkdir(parents=True, exist_ok=True)
    env.update(
        HOME=str(home),
        USERPROFILE=str(home),
        CHANTIER_CONFIG_HOME=str(home / "cfg"),
        CHANTIER_CLAUDE_PROJECTS=str(PROJECTS),
        CHANTIER_HOST="claude",
        CLAUDE_CODE_ENTRYPOINT="claude-desktop",
        CHANTIER_SKILL_DIR=str(checkout / "skills" / "chantier"),
        PYTHONPATH=str(checkout / "skills" / "chantier" / "scripts" / "cli" / "src"),
        PYTHONUTF8="1",
        GIT_CONFIG_GLOBAL=str(VERIFIER / "gitconfig"),
    )
    if session != "-":
        env["CLAUDE_CODE_SESSION_ID"] = session
    return env


def transcript(session: str, calls: int, first: str) -> None:
    slug = "".join(c if c.isalnum() else "-" for c in str(PROJ.resolve()))
    path = PROJECTS / slug / f"{session}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.999Z")
    usage = {
        "input_tokens": 10,
        "output_tokens": 900,
        "cache_read_input_tokens": 200_000,
        "cache_creation": {"ephemeral_1h_input_tokens": 20_000},
    }
    with path.open("a", encoding="utf-8") as out:
        out.write(json.dumps({"type": "user", "timestamp": now, "message": {"content": first}}) + "\n")
        for i in range(calls):
            body = {"id": f"{session}-{now}-{i}", "model": "claude-sonnet-5-5", "usage": usage}
            out.write(json.dumps({"type": "assistant", "timestamp": now, "message": body}) + "\n")
    print(f"transcript {session}.jsonl: +{calls} calls")


def main() -> int:
    if sys.argv[1] == "transcript":
        transcript(sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "go")
        return 0
    which, session, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    checkout = BASE if which == "base" else HEAD
    done = subprocess.run(
        [str(PYTHON), "-m", "chantier", *args],
        cwd=PROJ,
        env=environment(checkout, session),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )
    shown = " ".join(f'"{a}"' if " " in a else a for a in args)
    print(f"$ [{which}, session {session}] chantier {shown}")
    text = (done.stdout + done.stderr).rstrip()
    for real, made in ((str(SCRATCH), "<scratch>"), (SCRATCH.as_posix(), "<scratch>")):
        text = text.replace(real, made)
    print(text)
    print(f"exit={done.returncode}")
    return done.returncode


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
