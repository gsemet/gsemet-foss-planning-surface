"""Verifier harness: the CLI as a process, on scratch repositories under work/scratch/v.

`python h.py <repo> [--base] [--host=<h>] -- <chantier args>`: one call, its exit, out and err."""

import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

WT = Path(r"C:\Users\gaeta\Projets\chantier.worktrees\batch-37-CR-691")
MAIN = Path(r"C:\Users\gaeta\Projets\chantier")  # origin/main at a7b5f42: the "before"
WORK = Path(__file__).resolve().parent.parent
V = WORK / "scratch" / "v"
DROP = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV", "GIT_")


def env(base: bool = False, host: str = "claude") -> dict[str, str]:
    e = {k: v for k, v in os.environ.items() if not k.startswith(DROP)}
    code = MAIN if base else WT
    (V / "h").mkdir(parents=True, exist_ok=True)
    e.update(
        HOME=str(V / "h"),
        USERPROFILE=str(V / "h"),
        CHANTIER_CONFIG_HOME=str(V / "cfg"),
        CHANTIER_CLAUDE_PROJECTS=str(V / "t"),
        CHANTIER_SKILL_DIR=str(code / "skills" / "chantier"),
        CHANTIER_PLUGIN_ROOT=str(code),
        CHANTIER_HOST=host,
        CLAUDE_CODE_ENTRYPOINT="claude-desktop",
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
        GIT_AUTHOR_NAME="t",
        GIT_AUTHOR_EMAIL="t@example.com",
        GIT_COMMITTER_NAME="t",
        GIT_COMMITTER_EMAIL="t@example.com",
    )
    return e


def ch(repo: Path, *args: object, base: bool = False, host: str = "claude", show: bool = True):
    code_root = MAIN if base else WT
    exe = code_root / ".venv" / "Scripts" / "chantier.exe"
    argv = [str(exe), *map(str, args)]  # no --project: the scratch repo is the cwd
    p = subprocess.run(
        argv, cwd=repo, env=env(base, host), capture_output=True, text=True, encoding="utf-8"
    )
    out = p.stdout.splitlines()
    if show:
        tag = "base " if base else ""
        print(f"$ {tag}chantier {subprocess.list2cmdline(list(map(str, args)))}  -> exit {p.returncode}")
        for line in out:
            print("  | " + line.replace(str(V), "<v>").replace(V.as_posix(), "<v>"))
        for line in p.stderr.splitlines():
            print("  ! " + line.replace(str(V), "<v>").replace(V.as_posix(), "<v>"))
    return p.returncode, out, p.stderr


def git(cwd: Path, *args: str) -> str:
    p = subprocess.run(
        ["git", *args], cwd=cwd, env=env(), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode:
        raise SystemExit(f"git {args}: {p.stderr}")
    return p.stdout.strip()


def record(repo: Path) -> dict:
    return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))


def cr(repo: Path, cr_id: str) -> dict:
    return next(c for c in record(repo)["crs"] if c["id"] == cr_id)


def wipe(path: Path) -> None:
    def onerr(func, p, _):
        os.chmod(p, stat.S_IWRITE)
        func(p)

    if path.exists():
        shutil.rmtree(path, onerror=onerr)


def mk_repo(name: str) -> Path:
    repo = V / name
    wipe(repo)
    wipe(V / f"{name}.worktrees")
    repo.mkdir(parents=True)
    git(repo, "init", "--quiet", "-b", "main")
    (repo / "README.md").write_text("demo\n")
    (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
    git(repo, "add", ".")
    git(repo, "commit", "--quiet", "-m", "init")
    git(repo, "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")
    return repo


def prepared(repo: Path, title: str, spec: str | None = None) -> str:
    _, out, err = ch(repo, "file", title, show=False)
    assert out, err
    folder = out[0].removeprefix("filed ").split(";")[0]
    (repo / folder / "03-change-spec.md").write_text(
        spec or f"# {title}\n\nDo it.\n", encoding="utf-8"
    )
    return folder


def open_batch(repo: Path, *folders: str, args=(), host: str = "claude") -> list[str]:
    code, _, err = ch(
        repo, "open", *folders, "--default-branch", "main", *args, host=host, show=False
    )
    assert code == 0, err
    assert ch(repo, "foreman", "set", "local_foreman_t", "--epoch", 1, host=host, show=False)[0] == 0
    return [c["id"] for c in record(repo)["crs"]]


def transcript(agent: str, tokens: int, session: str = "uuid-f") -> None:
    """The steering transcript and an agent's one, whose last call reads `tokens`."""
    top = V / "t" / "s"
    (top / session / "subagents").mkdir(parents=True, exist_ok=True)
    (top / f"{session}.jsonl").write_text('{"type":"user"}\n', encoding="utf-8")
    line = {
        "type": "assistant",
        "message": {"model": "claude-sonnet-4-5", "usage": {"input_tokens": tokens}},
    }
    (top / session / "subagents" / f"agent-{agent}.jsonl").write_text(
        json.dumps(line) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    cut = args.index("--")
    head, rest = args[:cut], args[cut + 1 :]
    host = next((a.split("=", 1)[1] for a in head if a.startswith("--host=")), "claude")
    sys.stdout.reconfigure(encoding="utf-8")
    ch(V / head[0], *rest, base="--base" in head, host=host)
