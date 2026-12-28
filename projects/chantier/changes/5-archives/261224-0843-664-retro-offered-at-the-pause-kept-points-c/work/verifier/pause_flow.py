"""Real CLI flow to the pause on throwaway repositories under <scratch>, with the head's code.

Run: python pause_flow.py <head worktree> <scratch folder>
"""

import json
import os
import subprocess
import sys
from pathlib import Path

WT, SCRATCH = Path(sys.argv[1]), Path(sys.argv[2])
ENV = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE_", "COPILOT_")) and k != "AI_AGENT"
}
ENV.update(
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(SCRATCH / "cfg"),
    PYTHONUTF8="1",
)
CLI = ["uv", "run", "--no-sync", "--project", str(WT), "chantier"]


def run(cmd, cwd, env=ENV):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout.splitlines(), p.stderr


def ch(repo, *args, show=False, env=ENV):
    code, out, err = run([*CLI, *map(str, args)], repo, env)
    if code or show:
        print(f"$ chantier {' '.join(str(a) for a in args if not str(a).startswith(str(SCRATCH)))} -> exit {code}")
        for line in out if show else []:
            if line.startswith(("next:", "paused", "cleanup", "kept", "batch")) or code:
                print("   ", line)
        if err.strip():
            print("    stderr:", err.strip()[:600])
    return code, out


def git(repo, *args):
    run(["git", *args], repo)


def new_repo(name):
    repo = SCRATCH / name
    repo.mkdir(parents=True)
    git(repo, "init", "--quiet", "-b", "main")
    (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-m", "init")
    git(repo, "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")
    return repo


def prepared(repo, title):
    _, out = ch(repo, "file", title)
    folder = repo / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    return folder


def record(repo):
    return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))


def retro_files(repo):
    return sorted(p.name for p in (repo / ".agents/changes/4-batch").rglob("retro*"))


def flow(name, end):
    repo = new_repo(name)
    env = dict(ENV)
    print(f"\n=== {end}")
    if end == "no-cr":
        ch(repo, "open", "--default-branch", "main", show=True)
        env["CHANTIER_BATCH"] = record(repo)["id"]
        print("    status at open:", record(repo)["status"], "| retro files:", retro_files(repo))
        ch(repo, "foreman", "set", "local_foreman_t", "--epoch", 1, env=env)
        ch(repo, "order", "add", "--note", prepared(repo, "Late"), env=env)
    else:
        titles = ["One", "Two"]
        folders = [prepared(repo, t) for t in titles]
        ch(repo, "open", *folders, "--default-branch", "main", "--mode", "parallel")
        env["CHANTIER_BATCH"] = record(repo)["id"]
        ch(repo, "foreman", "set", "local_foreman_t", "--epoch", 1, env=env)
        if end == "released":
            ch(repo, "order", "add", "--note", prepared(repo, "Rel"), "--release", env=env, show=True)
    ids = [c["id"] for c in record(repo)["crs"]]
    leases = {}
    take = ids[:1] if end == "drop" else ids[:-1] if end == "released" else ids
    for cr in take:
        code, out = ch(repo, "take", cr, "--epoch", 1, env=env)
        for line in out:
            if "--lease" in line and cr not in leases:
                leases[cr] = line.split("--lease", 1)[1].split()[0].strip("`.,;)")
    last = ids[-1]
    if end == "cancel":
        ch(repo, "order", "drop", last, "--note", "trash", env=env, show=True)
        for o in record(repo)["orders"]:
            if not o.get("done"):
                ch(repo, "order", "done", o["id"], "--epoch", 1, env=env, show=True)
    for cr in ids[:-1]:
        ch(repo, "order", "merged", cr, "--epoch", 1, env=env)
    if end == "released":
        _, out = ch(repo, "take", last, "--epoch", 1, env=env)
        for line in out:
            if "--lease" in line and last not in leases:
                leases[last] = line.split("--lease", 1)[1].split()[0].strip("`.,;)")
    if end in ("merged-own", "no-cr"):
        ch(repo, "order", "merged", last, "--epoch", 1, env=env, show=True)
    elif end == "merged-chief":
        ch(repo, "order", "merged", last, env=env, show=True)
    elif end == "drop":
        ch(repo, "order", "drop", last, "--note", "trash", env=env, show=True)
    elif end == "cancel":
        ch(repo, "cancel", last, "--epoch", 1, env=env, show=True)
    elif end == "released":
        ch(repo, "release", "published", last, "--note", "v1.0.0 link", "--lease", leases.get(last, "1"), env=env, show=True)
        ch(repo, "handback", last, "ready", "v1.0.0", "--lease", leases.get(last, "1"), env=env, show=True)
    print("    status:", record(repo)["status"], "| retro files:", retro_files(repo))


print("head:", run(["git", "rev-parse", "HEAD"], WT)[1][0])
for n, e in enumerate(sys.argv[3:]):
    flow(f"p{n}", e)
