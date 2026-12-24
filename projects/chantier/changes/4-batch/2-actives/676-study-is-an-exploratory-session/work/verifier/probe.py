"""Verifier probe: run the real CLI (head or base) on throwaway projects under work/scratch.

usage: python probe.py new <name>
       python probe.py run <name> <head|base> <host> -- <chantier words...>
       python probe.py sh <name> -- <git words...>
Home, config and T3 store are made-up folders under the scratch folder. Output is printed with the
scratch folder written as <scratch> and the home folder as <home>.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
SCRATCH = WORK / "scratch" / "v"
EXE = {
    "head": Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-676/.venv/Scripts/chantier.exe"),
    "base": Path("C:/Users/gaeta/Projets/chantier/.venv/Scripts/chantier.exe"),
}


def env(host: str) -> dict[str, str]:
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "GIT_")
    out = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
    for var, folder in (
        ("HOME", "h"),
        ("USERPROFILE", "h"),
        ("CHANTIER_CONFIG_HOME", "cfg"),
        ("CHANTIER_T3CODE_DATA", "t3"),
    ):
        (SCRATCH / folder).mkdir(parents=True, exist_ok=True)
        out[var] = str(SCRATCH / folder)
    gitconfig = SCRATCH / "gitconfig"
    if not gitconfig.exists():
        gitconfig.write_text(
            "[user]\n\tname = t\n\temail = t@example.com\n[core]\n\tlongpaths = true\n",
            encoding="utf-8",
        )
    out["GIT_CONFIG_GLOBAL"] = str(gitconfig)
    out["CHANTIER_HOST"] = host
    out["PYTHONUTF8"] = "1"
    if host == "claude":
        out["CLAUDE_CODE_ENTRYPOINT"] = "claude-desktop"
    if host == "t3code":
        out["T3CODE_THREAD_ID"] = "probe-thread"
    return out


def clean(text: str) -> str:
    for path, name in ((SCRATCH, "<scratch>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix()):
            text = text.replace(form, name)
    return text


def call(args: list[str], cwd: Path, host: str = "claude") -> tuple[int, str]:
    done = subprocess.run(
        args,
        cwd=cwd,
        env=env(host),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
    )
    return done.returncode, done.stdout + done.stderr


def new(name: str) -> Path:
    repo = SCRATCH / name
    if repo.exists():
        shutil.rmtree(repo, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    repo.mkdir(parents=True)
    env("claude")
    call(["git", "init", "--quiet", "-b", "main"], repo)
    (repo / "README.md").write_text("demo\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", encoding="utf-8")
    (repo / ".gitignore").write_text(".agents/\n", encoding="utf-8")
    call(["git", "add", "."], repo)
    call(["git", "commit", "--quiet", "-m", "init"], repo)
    call(["git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git"], repo)
    return repo


def chantier(name: str, side: str, host: str, *words: str) -> tuple[int, str]:
    return call([str(EXE[side]), *words], SCRATCH / name, host)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    verb, name, *rest = sys.argv[1:]
    if verb == "new":
        print(clean(str(new(name))))
        return
    if verb == "sh":
        code, out = call(rest[1:], SCRATCH / name)
    else:
        side, host, _, *words = rest
        code, out = chantier(name, side, host, *words)
    print(clean(out).rstrip())
    print(f"[exit {code}]")


if __name__ == "__main__":
    main()
