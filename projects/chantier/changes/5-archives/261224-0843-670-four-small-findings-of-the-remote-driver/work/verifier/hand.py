"""Verifier's by-hand run of CR-670: a scratch repository and planning folder of its own.

usage: python -I hand.py <worktree> <scratch folder>
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

WORKTREE = Path(sys.argv[1])
ROOT = Path(sys.argv[2])
OWN = "mcp:11111111-2222-3333-4444-555555555555"  # made up


def clean_env(**extra):
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
    env.update(
        {
            "CHANTIER_HOST": "t3code",
            "T3CODE_THREAD_ID": OWN,
            "CHANTIER_CONFIG_HOME": str(ROOT / "config"),
            "CHANTIER_SKILL_DIR": str(WORKTREE / "skills" / "chantier"),
            "PYTHONUTF8": "1",
        }
    )
    env.update(extra)
    return env


def shown(text):
    for root in (str(ROOT), ROOT.as_posix()):
        text = text.replace(root, "<scratch>")
    for root in (str(WORKTREE), WORKTREE.as_posix()):
        text = text.replace(root, "<worktree>")
    home = Path.home()
    for root in (str(home), home.as_posix()):
        text = text.replace(root, "<home>")
    return text


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def chantier(repo, *args, extra=None, quiet=False):
    env = clean_env(**(extra or {}))
    done = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(WORKTREE), "chantier", *args],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if not quiet:
        marks = " ".join(f"{k}={v!r}" for k, v in (extra or {}).items())
        print(f"$ {marks + ' ' if marks else ''}chantier {shown(' '.join(args))}")
        print(shown((done.stdout + done.stderr).rstrip()))
        print(f"[exit {done.returncode}]")
    return done


def new_project(name):
    repo = ROOT / name
    repo.mkdir(parents=True)
    subprocess.run(["git", "init", "--quiet", "-b", "main", str(repo)], check=True)
    (repo / "README.md").write_text("demo\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-m", "init")
    git(repo, "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")
    folders = []
    for title in ("Lease one", "Lease two"):
        done = chantier(repo, "file", title, quiet=True)
        assert done.returncode == 0, shown(done.stdout + done.stderr)
        folder = repo / done.stdout.splitlines()[0].removeprefix("filed ").split(";")[0]
        (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
        folders.append(str(folder))
    done = chantier(repo, "open", *folders, "--default-branch", "main", "--slots", "2", quiet=True)
    assert done.returncode == 0, shown(done.stdout + done.stderr)
    return repo


def record(repo):
    found = json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))
    events = (repo / ".agents/changes/4-batch/events.jsonl").read_text("utf-8").splitlines()
    sessions = [e["session"] for e in map(json.loads, events) if e["kind"] == "foreman"]
    print(f"batch.json foreman={found.get('foreman')!r}; `foreman` event sessions={sessions}")
    return found


if ROOT.exists():
    sys.exit(f"{shown(str(ROOT))} exists: remove it first")
ROOT.mkdir(parents=True)

print(f"# own id: T3CODE_THREAD_ID={OWN} (made up), CHANTIER_HOST=t3code")
print("\n## 1. another id typed")
repo = new_project("another")
batch = record(repo)
cr = batch["crs"][0]["id"]
b = batch["id"]
chantier(repo, "foreman", "set", "local_typed_wrong", "--epoch", "2", "--batch", b)
record(repo)
chantier(repo, "foreman", "set", "local_typed_wrong", "--epoch", "1", "--batch", b)
record(repo)
chantier(repo, "foreman", "get", "--batch", b)
chantier(repo, "take", cr, "--epoch", "1", "--batch", b)
chantier(repo, "lease", cr, "--batch", b)
chantier(repo, "take", cr, "--note", "resume: probe", "--epoch", "1", "--batch", b)
chantier(repo, "access", "claim", cr, "--epoch", "1", "--batch", b)
chantier(repo, "access", "push", cr, "--lease", "1", "--batch", b)
chantier(repo, "handoff", cr, "--batch", b)
chantier(repo, "host", "write-guard", "--batch", b)
chantier(repo, "host", "driver-start-folder", "--batch", b)

for title, name, typed, extra in (
    ("2. the same id typed", "same", OWN, None),
    ("3. own id empty", "empty", "local_typed_wrong", {"T3CODE_THREAD_ID": ""}),
    ("4. run for a Board's client (CHANTIER_VIA_SERVER set)", "server", "local_typed", {"CHANTIER_VIA_SERVER": "1"}),
    ("5. Claude Code host", "claude", "local_typed", {"CHANTIER_HOST": "claude", "CLAUDE_CODE_SESSION_ID": "uuid-own"}),
):
    print(f"\n## {title}")
    repo = new_project(name)
    b = json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))["id"]
    chantier(repo, "foreman", "set", typed, "--epoch", "1", "--batch", b, extra=extra)
    record(repo)

left = [str(p.relative_to(ROOT)) for p in ROOT.rglob("board.json")]
print(f"\nboard.json entries left by these runs: {left or 'none'}")
