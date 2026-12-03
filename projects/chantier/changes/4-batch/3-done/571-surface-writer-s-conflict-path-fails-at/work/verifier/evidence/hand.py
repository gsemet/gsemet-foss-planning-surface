"""The Verifier's hand run: a throwaway planning surface, a real board and its writer.

usage: hand.py <worktree> <name> setup | serve | publish | unpublished | stop
The surface is `<this folder>/<name>/s`, with its bare origin and a second clone beside it.
Every git write is checked to land in that throwaway repository.
"""

import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

worktree, name, action = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
root = Path(__file__).resolve().parent / name
surface, origin, other, code = root / "s", root / "o.git", root / "c", root / "code"
state = surface / "projects" / "demo" / "changes"
src = worktree / "skills" / "chantier" / "scripts" / "cli" / "src"

for var in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CHANTIER_PLUGIN_ROOT", "T3CODE_THREAD_ID",
            "COPILOT_AGENT_SESSION_ID"):
    os.environ.pop(var, None)
os.environ.update({
    "PYTHONPATH": str(src),
    "CHANTIER_SKILL_DIR": str(worktree / "skills" / "chantier"),
    "CHANTIER_CONFIG_HOME": str(root / "config"),
    "CHANTIER_CLAUDE_PROJECTS": str(root / "claude-projects"),
    "CHANTIER_HOST": "claude",
    "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
    "CLAUDE_CODE_SESSION_ID": "uuid-verifier",
    "CHANTIER_WRITER_TEST_TIMES": "1:1:3:2:60",
    "GIT_CEILING_DIRECTORIES": str(root),
})


def run(*args: str, cwd: Path, ok: bool = True) -> str:
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if ok and p.returncode != 0:
        raise SystemExit(f"{args} exit {p.returncode}: {p.stdout}{p.stderr}")
    return (p.stdout + p.stderr).rstrip()


def git(*args: str, cwd: Path = surface, ok: bool = True, show: bool = False) -> str:
    top = Path(run("git", "rev-parse", "--show-toplevel", cwd=cwd)).resolve()
    assert top == cwd.resolve(), f"not the throwaway repository: {top} for {cwd}"
    out = run("git", *args, cwd=cwd, ok=ok)
    if show:
        print(f"$ git {' '.join(args)}\n{out}")
    return out


def bare(*args: str) -> str:
    return run("git", "--git-dir", str(origin), *args, cwd=root)


def chantier(*args: str) -> str:
    return run(sys.executable, "-m", "chantier", "--project", str(state.parent), *args, cwd=root)


def writer() -> dict:
    return json.loads((surface / ".git" / "chantier" / "server.json").read_text(encoding="utf-8"))["writer"]


def journal() -> list[dict]:
    file = state / "forge-journal.jsonl"
    lines = file.read_text(encoding="utf-8").splitlines() if file.is_file() else []
    return [x for x in map(json.loads, lines) if x.get("source") == "writer"]


def short_journal() -> list[str]:
    return [f"{x['type']} reason={x.get('reason', '-')} after={x.get('after', '-')}" for x in journal()]


def until(then, what: str, timeout: float = 30) -> None:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        try:
            if then():
                return
        except (OSError, ValueError, KeyError):
            pass
        time.sleep(0.25)
    raise SystemExit(f"timed out: {what}; writer={writer()} journal={short_journal()}")


def synced() -> bool:
    return (writer()["state"] == "synced" and bare("rev-parse", "main") == git("rev-parse", "HEAD")
            and not git("status", "--porcelain", "--", "projects"))


def show(label: str) -> None:
    w = writer()
    print(f"-- {label}: writer state={w['state']} reason={w['reason']!r} text={w['text']!r}")
    print(f"   journal: {short_journal()}")


def setup() -> None:
    root.mkdir()
    for folder, extra in ((origin, ["--bare"]), (surface, []), (code, [])):
        run("git", "init", "-q", *extra, "-b", "main", str(folder), cwd=root)
    for repo in (surface, code):
        git("config", "user.name", "verifier", cwd=repo)
        git("config", "user.email", "verifier@example.com", cwd=repo)
    (surface / "projects" / "demo").mkdir(parents=True)
    (surface / "projects" / "demo" / "checkout.yml").write_text("repo: ../../../code\nworktrees: ../../../wt\n")
    (surface / "projects" / "demo" / "project.md").write_text("# demo\n")
    (surface / "outside.md").write_text("base\n")
    git("add", "-A")
    git("commit", "-qm", "init")
    git("remote", "add", "origin", str(origin))
    git("push", "-q", "-u", "origin", "main")
    git("remote", "set-head", "origin", "main")
    run("git", "clone", "-q", str(origin), str(other), cwd=root)
    git("config", "user.name", "second", cwd=other)
    git("config", "user.email", "second@example.com", cwd=other)
    # `init` needs a live writer; the folder it makes is written by hand here
    state.mkdir(parents=True)
    print("setup done; longest origin path:", len(str(origin)) + 55)


def serve() -> None:
    sys.path.insert(0, str(src))
    import runpy

    sys.argv = ["chantier", "--project", str(state.parent), "serve", "--host", "127.0.0.1",
                "--port", "0", "--seat", "sess-v", "--stop-idle"]
    runpy.run_module("chantier", run_name="__main__")


def other_pushes(rel: str, text: str) -> None:
    git("pull", "-q", cwd=other)
    (other / rel).parent.mkdir(parents=True, exist_ok=True)
    (other / rel).write_text(text)
    git("add", rel, cwd=other)
    git("commit", "-qm", "from the second clone", cwd=other)
    git("push", "-q", "origin", "main", cwd=other)


def conflicting_pop(rel: str, published: bool) -> None:
    file = surface / rel
    file.parent.mkdir(parents=True, exist_ok=True)
    if published:
        file.write_text("base\n")
        until(lambda: synced() and "base" in bare("show", f"main:{rel}"), "base published")
    file.write_text("stashed\n")
    git("stash", "push", "-q", "--", rel, show=True)
    file.write_text("by hand\n")
    git("commit", "-qm", "by hand", "--", rel, show=True)
    until(lambda: synced() and bare("show", f"main:{rel}") == "by hand", "the hand commit pushed")
    show("before the pop")
    git("stash", "pop", ok=False, show=True)


def blocked_flow(rel: str) -> tuple[str, str, str]:
    head, pushed = git("rev-parse", "HEAD"), bare("rev-parse", "main")
    until(lambda: writer()["state"] == "blocked", "blocked")
    (state / "pending-while-blocked.md").write_text("pending\n")  # a publishable change waits
    other_pushes("projects/demo/changes/from-clone.md", "theirs\n")  # and the origin moves
    pushed, upstream = bare("rev-parse", "main"), git("rev-parse", "origin/main")
    time.sleep(8)  # several cycles (every 1 s, fetch due every 2 s)
    show("after 8 s of cycles")
    git("status", "--porcelain", "-uall", show=True)
    git("stash", "list", show=True)
    print("   HEAD unmoved:", git("rev-parse", "HEAD") == head,
          "| origin/main ref unmoved (no fetch):", git("rev-parse", "origin/main") == upstream,
          "| origin main is the second clone's only:", bare("rev-parse", "main") == pushed)
    print("   markers in the origin's whole history:", "<<<<<<<" in bare("log", "-p", "--all"))
    print("   seat's writer line:", next((x for x in chantier("seat").splitlines() if x.startswith("writer:")), "?"))
    print("   journal text:", journal()[-1].get("text"))
    return head, pushed, git("stash", "list")


def publish() -> None:
    rel = "projects/demo/changes/notes.md"
    conflicting_pop(rel, published=True)
    _, _, stash = blocked_flow(rel)
    (surface / rel).write_text("resolved\n")
    git("add", rel, show=True)
    until(lambda: synced() and bare("show", f"main:{rel}") == "resolved", "resolution pushed")
    time.sleep(4)
    show("after resolve + git add")
    print("   origin holds:", repr(bare("show", f"main:{rel}")),
          "| markers in history:", "<<<<<<<" in bare("log", "-p", "--all"),
          "| pending file pushed:", bare("show", "main:projects/demo/changes/pending-while-blocked.md"),
          "| stash untouched:", git("stash", "list") == stash)
    print("   writer's commits:", git("log", "--format=%an %s", "-6"))


def unpublished() -> None:
    rel = "outside.md"
    until(synced, "synced at start")
    conflicting_pop_outside(rel)
    _, _, stash = blocked_flow(rel)
    (surface / rel).write_text("resolved\n")
    git("add", rel, show=True)
    git("restore", "--staged", rel, show=True)
    until(lambda: synced(), "synced after the way out")
    time.sleep(6)
    show("after resolve + git add + git restore --staged, 6 s later")
    git("status", "--porcelain", "-uall", show=True)
    git("stash", "list", show=True)
    print("   working tree:", repr((surface / rel).read_text()),
          "| HEAD holds:", repr(git("show", f"HEAD:{rel}")),
          "| origin holds:", repr(bare("show", f"main:{rel}")),
          "| stash untouched:", git("stash", "list") == stash,
          "| pending file pushed:", bare("show", "main:projects/demo/changes/pending-while-blocked.md"))


def conflicting_pop_outside(rel: str) -> None:
    file = surface / rel
    file.write_text("stashed\n")
    git("stash", "push", "-q", "--", rel, show=True)
    file.write_text("by hand\n")
    git("commit", "-qm", "by hand", "--", rel, show=True)
    until(lambda: writer()["state"] == "synced" and bare("show", f"main:{rel}") == "by hand",
          "the hand commit pushed")
    show("before the pop")
    git("stash", "pop", ok=False, show=True)


def seat() -> None:
    print(chantier("init"))
    print(chantier("seat", "take", "sess-v", "--env", "remote", "--title", "[remote] verifier", "--link", "l"))
    until(synced, "synced after the seat")
    show("seated")


def entry() -> None:
    data = json.loads((surface / ".git" / "chantier" / "server.json").read_text(encoding="utf-8"))
    print({k: sorted(v) if isinstance(v, dict) else type(v).__name__ for k, v in data.items()})


{"setup": setup, "serve": serve, "publish": publish, "unpublished": unpublished, "seat": seat, "entry": entry}[action]()
