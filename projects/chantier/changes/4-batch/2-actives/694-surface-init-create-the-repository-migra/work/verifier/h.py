"""Verifier harness for CR-694: runs the worktree's CLI on temporary repositories under
`work/scratch/v`, with its own git and chantier configuration; every output is stripped of the
scratch root, the worktree and the user's home."""

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
ROOT = WORK / "scratch" / "v"
WORKTREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-694")
EVIDENCE = WORK / "verifier" / "evidence"


def env() -> dict[str, str]:
    e = {
        k: v
        for k, v in os.environ.items()
        if not k.upper().startswith(("CHANTIER", "CLAUDE", "T3CODE", "GIT_", "VIRTUAL_ENV"))
    }
    e["CHANTIER_CONFIG_HOME"] = str(ROOT / "cfg")
    e["GIT_CONFIG_GLOBAL"] = str(ROOT / "gitconfig")
    e["PYTHONUTF8"] = "1"
    e["CHANTIER_HOST"] = "claude"
    e["CLAUDE_CODE_SESSION_ID"] = "00000000-0000-4000-8000-000000000001"  # made up
    e["GIT_TERMINAL_PROMPT"] = "0"
    return e


def clean(text: str) -> str:
    pairs = [(ROOT, "<tmp>"), (WORKTREE, "<worktree>"), (Path.home(), "<home>")]
    for path, name in pairs:
        parts = [re.escape(p) for p in re.split(r"[\\/]+", str(path)) if p]
        text = re.sub(r"(?:\\\\\?\\)?" + r"(?:[\\/]+)".join(parts), name, text, flags=re.I)
    for user in {os.environ.get("USERNAME", ""), Path.home().name}:
        if user:
            text = re.sub(re.escape(user), "<user>", text, flags=re.I)
    return text


def sh(*args: object, cwd: Path, check: bool = True, quiet: bool = False) -> tuple[int, str]:
    r = subprocess.run(
        [str(a) for a in args],
        cwd=cwd,
        env=env(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
    )
    out = r.stdout + r.stderr
    if not quiet:
        shown = " ".join(str(a) for a in args)
        print(clean(f"$ [{Path(cwd).relative_to(ROOT).as_posix()}] {shown}\n{out.rstrip()}\n-> exit {r.returncode}\n"))
    if check and r.returncode:
        sys.exit(clean(f"failed: {args}: {out}"))
    return r.returncode, out


def ch(*args: object, cwd: Path, check: bool = False, quiet: bool = False) -> tuple[int, str]:
    """The worktree's CLI."""
    exe = ["uv", "run", "--no-sync", "--project", WORKTREE.as_posix(), "chantier"]
    return sh(*exe, *args, cwd=cwd, check=check, quiet=quiet)


def git(*args: object, cwd: Path, check: bool = True, quiet: bool = False) -> str:
    return sh("git", *args, cwd=cwd, check=check, quiet=quiet)[1]


def tree(folder: Path, skip: tuple[str, ...] = ()) -> dict[str, str]:
    """Each entry below `folder`: a file's digest, `dir` or `link`; no link is entered."""
    out: dict[str, str] = {}

    def walk(path: Path, prefix: str) -> None:
        for e in os.scandir(path):
            rel = prefix + e.name
            if any(re.fullmatch(p, rel) for p in skip):
                continue
            if e.is_symlink() or e.is_junction():
                out[rel] = "link"
            elif e.is_dir(follow_symlinks=False):
                out[rel] = "dir"
                walk(Path(e.path), rel + "/")
            else:
                try:
                    out[rel] = hashlib.sha256(Path(e.path).read_bytes()).hexdigest()
                except PermissionError:
                    out[rel] = "locked"

    walk(folder, "")
    return out


def write(base: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        (base / name).parent.mkdir(parents=True, exist_ok=True)
        (base / name).write_bytes(text.encode())
