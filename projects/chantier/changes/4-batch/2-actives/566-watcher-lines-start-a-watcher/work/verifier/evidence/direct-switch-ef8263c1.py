"""CR-566 area 1, the steering switch: a Chief of Staff (`mcp:<uuid>`) takes a batch over from its
Foreman by typing the bare `<uuid>`; the whole id is recorded and compared.

Usage: python direct-switch.py <worktree> <scratch folder>
"""

import json
import os
import subprocess
import sys
from pathlib import Path

WT = Path(sys.argv[1]).resolve()
RUN = Path(sys.argv[2]).resolve()
CHIEF = "5f0c2d4e-1111-2222-3333-444455556666"
CLI = ["uv", "run", "--no-sync", "--project", str(WT), "chantier"]


def env(thread: str) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items()
         if not k.upper().startswith(("CHANTIER", "T3CODE", "CLAUDE", "COPILOT"))
         and k.upper() not in ("AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")}
    e.update(CHANTIER_HOST="t3code", T3CODE_THREAD_ID=thread, PYTHONUTF8="1",
             CHANTIER_CONFIG_HOME=str(RUN / "cfg"), HOME=str(RUN / "home"),
             USERPROFILE=str(RUN / "home"), PYTHONDONTWRITEBYTECODE="1")
    return e


def cli(thread: str, *args: str, show: bool = True) -> list[str]:
    p = subprocess.run([*CLI, *args], cwd=repo, env=env(thread), capture_output=True, text=True,
                       encoding="utf-8", timeout=120)
    out = p.stdout.splitlines()
    if show:
        print(f"$ [T3CODE_THREAD_ID={thread}] chantier {' '.join(args)}\n  exit {p.returncode}")
        for line in out:
            print("  | " + line.replace(WT.as_posix(), "<wt>"))
        if p.stderr.strip():
            print("  stderr: " + p.stderr.strip()[-400:])
    else:
        assert p.returncode == 0, p.stderr
    return out


repo = RUN / "d"
(RUN / "cfg").mkdir(parents=True)
(RUN / "home").mkdir()
repo.mkdir()
(repo / "AGENTS.md").write_text("# P\n\nRun `just check`.\n")
for args in (["init", "--quiet", "-b", "main"], ["add", "."],
             ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "i"],
             ["remote", "add", "origin", "git@gitlab.example.com:acme/demo.git"]):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
chief, fore = f"mcp:{CHIEF}", "mcp:foreman-thread"
out = cli(chief, "file", "Alpha", show=False)
folder = repo / out[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# Alpha\n\nDo it.\n", encoding="utf-8")
cli(chief, "seat", "take", chief, show=False)
cli(chief, "open", str(folder), "--default-branch", "main", show=False)
record = repo / ".agents/changes/4-batch/batch.json"


def state() -> None:
    d = json.loads(record.read_text("utf-8"))
    print(f"  record: steering={d['steering']} chief_transcript={d.get('chief_transcript')!r} "
          f"foreman_transcript={d.get('foreman_transcript')!r} "
          f"transcripts={d.get('foreman_transcripts')}")


cli(chief, "foreman", "set", "mcp:foreman-session", "--epoch", "1", show=False)
cli(fore, "foreman", "transcript", fore, "--epoch", "1", "--batch", "batch-01")
state()
cli(chief, "foreman", "set", chief, "--epoch", "2", show=False)
cli(chief, "foreman", "transcript", CHIEF, "--epoch", "2", "--batch", "batch-01")
state()
