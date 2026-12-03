"""The real CLI flow of CR-563 in a throwaway project: `order merged` first and repeated.

usage: python flow.py <label> <tree whose CLI runs> <scratch folder>
Every command runs with the throwaway repository as its working folder, no --project, no
CHANTIER_ROOT and a config folder of its own: nothing live is aimed at.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

label, tree, scratch = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
repo = scratch / f"p{label}"
repo.mkdir(parents=True)

env = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "AI_AGENT", "T3CODE_THREAD", "COPILOT_", "VIRTUAL_ENV"))
}
env |= {
    "CHANTIER_CONFIG_HOME": str(scratch / f"cfg{label}"),
    "T3CODE_THREAD_ID": "verifier-scratch-thread",  # the host is T3 Code, as in the CR
    "CHANTIER_T3CODE_DATA": str(scratch / "no-t3-store"),
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTHONIOENCODING": "utf-8",
}


def clean(text: str) -> str:
    for p in (str(scratch), scratch.as_posix()):
        text = text.replace(p, "<scratch>")
    home = Path.home()
    for p in (str(home), home.as_posix()):
        text = text.replace(p, "<home>")
    return text


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def git(*a: str) -> str:
    return subprocess.run(
        ["git", *a], cwd=repo, check=True, capture_output=True, text=True, encoding="utf-8"
    ).stdout.strip()


def record() -> dict:
    return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))


def hashes() -> dict[str, str]:
    base = repo / ".agents/changes"
    return {
        f.relative_to(base).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()[:12]
        for f in base.rglob("*")
        if f.is_file() and f.name != ".lock"
    }


def counts() -> str:
    d = record()
    n = len((repo / ".agents/changes/4-batch/events.jsonl").read_text("utf-8").splitlines())
    st = " ".join(f"{c['id']}={c['status']}" for c in d["crs"])
    return f"batch={d.get('status')} orders={len(d.get('orders', []))} events={n} {st}"


def run(*a: str, watch: bool = False, quiet: bool = False) -> tuple[int, list[str]]:
    before = hashes() if watch else {}
    r = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(tree), "chantier", *a],
        cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    out = r.stdout.splitlines()
    if not quiet:
        say(f"$ chantier {' '.join(a)}")
        for line in out:
            say(f"  | {line}")
        for line in r.stderr.splitlines():
            say(f"  ! {line}")
        say(f"  exit {r.returncode}")
    if watch:
        after = hashes()
        changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
        for f in ("4-batch/batch.json", "4-batch/events.jsonl"):
            say(f"  {f}: sha256 {before.get(f)} -> {after.get(f)}"
                f" {'identical' if before.get(f) == after.get(f) else 'CHANGED'}")
        say(f"  files of the planning folder changed: {changed or 'none'}")
        say(f"  {counts()}")
    return r.returncode, out


git("init", "-q", "-b", "main")
git("config", "user.email", "verifier@example.invalid")
git("config", "user.name", "verifier")
(repo / "AGENTS.md").write_text("# Rules\n", encoding="utf-8")
git("add", "AGENTS.md")
git("commit", "-q", "-m", "base")
origin = scratch / f"o{label}.git"
git("init", "-q", "--bare", "-b", "main", str(origin))
git("remote", "add", "origin", str(origin))
git("push", "-q", "origin", "main")

say(f"== {label}: CLI of {tree.name} at " + subprocess.run(
    ["git", "-C", str(tree), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip())

folders = []
for title in ("Alpha", "Rel"):
    code, out = run("file", title, quiet=True)
    folder = repo / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}" + chr(10) * 2 + "Do it." + chr(10), encoding="utf-8")
    folders.append(str(folder))
assert run("open", *folders, "--default-branch", "main", "--release", "2", quiet=True)[0] == 0
bid = record()["id"]
A, R = [c["id"] for c in record()["crs"]]
say(f"setup: {A} a change, {R} kind {record()['crs'][1].get('kind')}")
for cr in (A, R, R):
    run("order", "merged", cr, "--batch", bid, watch=True)
