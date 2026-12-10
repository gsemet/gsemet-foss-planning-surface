"""The three `release go` answers through the real CLI, on a scratch project: base and head.

Usage: python release_go_answers.py <head worktree> <base worktree> <scratch folder>
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

head, base, scratch = (Path(a) for a in sys.argv[1:4])
SRC = "skills/chantier/scripts/cli/src"
PYTHON = head / ".venv" / "Scripts" / "python.exe"
RUN = "import sys; sys.path.insert(0, sys.argv.pop(1)); from chantier.cli import main; sys.exit(main())"


def env_for(home: Path) -> dict[str, str]:
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT")
    env = {k: v for k, v in os.environ.items() if not k.startswith(drop)}
    env.update(HOME=str(home), USERPROFILE=str(home), CHANTIER_CONFIG_HOME=str(home / "cfg"))
    env["PYTHONUTF8"] = "1"
    env["CHANTIER_HOST"] = "claude"
    return env


for name, tree in (("base e2e8b08", base), ("head 40dbe1b", head)):
    root = scratch / ("pb" if tree == base else "ph")
    root.mkdir(parents=True)
    env = env_for(scratch)
    git = ["git", "-C", str(root)]
    subprocess.run([*git, "init", "-q", "-b", "main"], check=True)
    ident = ["-c", "user.name=probe", "-c", "user.email=probe@example.com"]
    subprocess.run([*git, *ident, "commit", "-q", "--allow-empty", "-m", "start"], check=True)

    bare = scratch / (root.name + ".git")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(bare)], check=True)
    subprocess.run([*git, "remote", "add", "origin", str(bare)], check=True)
    subprocess.run([*git, "push", "-q", "-u", "origin", "main"], check=True)
    subprocess.run([*git, "remote", "set-head", "origin", "main"], check=True)

    def cli(*args: str, tree: Path = tree, root: Path = root) -> tuple[int, str]:
        done = subprocess.run(
            [str(PYTHON), "-B", "-c", RUN, str(tree / SRC), *args],
            cwd=root, env=env, capture_output=True, text=True, encoding="utf-8", check=False,
        )
        return done.returncode, (done.stdout + done.stderr).strip()

    def must(*args: str) -> str:
        code, out = cli(*args)
        if code != 0:
            raise SystemExit(f"{args}: exit {code}: {out}")
        return out

    def prepared(title: str) -> str:
        out = must("file", title)
        folder = root / out.splitlines()[0].removeprefix("filed ").split(";")[0]
        (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
        return str(folder)

    must("open", prepared("Alpha"), "--mode", "stack", "--default-branch", "main")
    record_path = root / ".agents" / "changes" / "4-batch" / "batch.json"
    batch = json.loads(record_path.read_text("utf-8"))["id"]
    must("order", "add", "--release", "--note", prepared("Release one"), "--batch", batch)

    def patch(i: int, **values: str) -> None:
        data = json.loads(record_path.read_text("utf-8"))
        data["crs"][i].update(values)
        record_path.write_text(json.dumps(data), encoding="utf-8")

    ids = [c["id"] for c in json.loads(record_path.read_text("utf-8"))["crs"]]

    def go(label: str) -> None:
        code, out = cli("release", "go", ids[1], "--note", "push the release branch", "--batch", batch)
        print(f"[{name}] {label}: exit {code}\n  {out}")

    patch(0, status="ready")
    go("stacked CR ready, not merged")
    patch(0, status="merged")
    go("nothing allows it")
    patch(1, pr="https://github.com/o/r/pull/346")
    go("release PR recorded, no grant")
    events = (record_path.parent / "events.jsonl").read_text("utf-8").splitlines()
    results = [e["result"] for e in map(json.loads, events) if e["kind"] == "release-go"]
    print(f"[{name}] release-go events: {results}")
