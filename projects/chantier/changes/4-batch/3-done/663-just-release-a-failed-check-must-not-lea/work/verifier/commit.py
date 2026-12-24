"""`commit-release` by hand in one throwaway clone per case: commit.py <root of the clones> <source repository>.

Never run against the worktree or the main checkout.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
assert ROOT.name == "cr663v", "throwaway clones only"
SOURCE = sys.argv[2]  # the clone to copy from
HEAD = "3def9938df92bdface70313a28638448dc4781f2"
PREP = Path(__file__).with_name("prep.py")
RELEASE = ("uv", "run", "--script", "scripts/version.py", "commit-release", "patch")


def sh(cwd: Path, *args: str, ok: bool = False) -> subprocess.CompletedProcess[str]:
    done = subprocess.run(
        args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    if not ok and done.returncode:
        raise SystemExit(f"{args} -> {done.returncode}\n{done.stdout}{done.stderr}")
    return done


def show(label: str, done: subprocess.CompletedProcess[str]) -> None:
    print(f"[{label}] exit {done.returncode}")
    for line in (done.stdout + done.stderr).strip().splitlines():
        print("   ", line[:200])


def clone(name: str, prepare: bool = True) -> Path:
    path = ROOT / name
    sh(ROOT, "git", "clone", "-q", SOURCE, str(path))
    sh(path, "git", "checkout", "-q", "--detach", HEAD)
    if prepare:
        sh(path, sys.executable, str(PREP), str(path), "0.19.1", "valid")
    return path


def carriers(path: Path) -> list[str]:
    """The files of scripts/version.py's TARGETS, read by the script itself."""
    code = (
        "import sys; sys.path.insert(0, 'scripts'); import version as v; "
        "print('\\n'.join(p.relative_to(v.ROOT).as_posix() for p, _, _ in v.TARGETS))"
    )
    return sorted(set(sh(path, sys.executable, "-B", "-c", code).stdout.split()))


def snapshot(path: Path) -> dict[str, bytes]:
    return {f: (path / f).read_bytes() for f in carriers(path)}


def summary(path: Path) -> None:
    head = sh(path, "git", "log", "-1", "--format=%s | parent %p").stdout.strip()
    files = sh(path, "git", "show", "--name-only", "--format=", "HEAD").stdout.split()
    held = set(carriers(path))
    print("    HEAD:", head)
    print(
        f"    commit holds {len(files)} files: {len(held & set(files))}/{len(held)} version files;"
        f" others {sorted(set(files) - held)}"
    )
    status = sh(path, "git", "status", "--porcelain").stdout.strip().splitlines()
    print("    status after:", status)
    print("    version:", sh(path, "uv", "run", "--script", "scripts/version.py", "show").stdout.strip())


print("== A: one commit, an unrelated untracked file left out")
a = clone("c-commit")
(a / "scratch.txt").write_text("keep\n", encoding="utf-8")
count = int(sh(a, "git", "rev-list", "--count", "HEAD").stdout)
show("commit-release", sh(a, *RELEASE, ok=True))
print("    new commits:", int(sh(a, "git", "rev-list", "--count", "HEAD").stdout) - count)
summary(a)
show("just release again, after the commit", sh(a, "just", "release", ok=True))

print("== B: a refusing pre-commit hook, then a second run without it")
b = clone("c-hook")
with (b / "README.md").open("ab") as readme:
    readme.write(b"\nunrelated edit\n")
edited = (b / "README.md").read_bytes()
hook = b / ".git" / "hooks" / "pre-commit"
hook.write_bytes(b"#!/bin/sh\necho refused by the hook >&2\nexit 1\n")
before, head = snapshot(b), sh(b, "git", "rev-parse", "HEAD").stdout
show("commit-release with the hook", sh(b, *RELEASE, ok=True))
after = snapshot(b)
print(f"    version files: {len(before)}; CRLF among them: {sum(b'\r\n' in x for x in before.values())}")
print("    every version file's bytes restored:", before == after)
print("    no commit:", sh(b, "git", "rev-parse", "HEAD").stdout == head)
print("    unrelated edit survives:", (b / "README.md").read_bytes() == edited)
print("    status:", sh(b, "git", "status", "--porcelain").stdout.strip().splitlines())
hook.unlink()
show("commit-release without the hook", sh(b, *RELEASE, ok=True))
summary(b)

print("== C: a tree bumped and not committed")
c = clone("c-bumped")
sh(c, "uv", "run", "--script", "scripts/version.py", "set", "0.19.1")
print("    modified before:", len(sh(c, "git", "diff", "--name-only").stdout.split()))
show("commit-release", sh(c, *RELEASE, ok=True))
summary(c)

print("== D: a half-bumped tree")
d = clone("c-half")
sh(d, "uv", "run", "--script", "scripts/version.py", "set", "0.19.1")
changed = sh(d, "git", "diff", "--name-only").stdout.split()
sh(d, "git", "checkout", "--", *changed[::2])
print(f"    {len(changed) - len(changed[::2])} of {len(changed)} files bumped")
show("next", sh(d, "uv", "run", "--script", "scripts/version.py", "next", "patch", ok=True))
show("uv lock --check (a step of lint), for information", sh(d, "uv", "lock", "--check", ok=True))
show("commit-release", sh(d, *RELEASE, ok=True))
summary(d)

print("== E: a third version in one file")
e = clone("c-third")
project = e / "pyproject.toml"
project.write_bytes(project.read_bytes().replace(b'version = "0.19.0"', b'version = "9999.0.0"', 1))
before, head = snapshot(e), sh(e, "git", "rev-parse", "HEAD").stdout
status = sh(e, "git", "status", "--porcelain").stdout
show("commit-release", sh(e, *RELEASE, ok=True))
show("just release", sh(e, "just", "release", ok=True))
print("    bytes unchanged:", before == snapshot(e))
print("    status unchanged:", sh(e, "git", "status", "--porcelain").stdout == status)
print("    no commit:", sh(e, "git", "rev-parse", "HEAD").stdout == head)
show("way out as named: just version 0.19.0", sh(e, "just", "version", "0.19.0", ok=True))
show("next after it", sh(e, "uv", "run", "--script", "scripts/version.py", "next", ok=True))

print("== F: a third version in every file, then the named way out")
f = clone("c-third-all")
sh(f, "uv", "run", "--script", "scripts/version.py", "set", "0.20.0")
show("just release", sh(f, "just", "release", ok=True))
show("just version 0.19.0", sh(f, "just", "version", "0.19.0", ok=True))
show("next after it", sh(f, "uv", "run", "--script", "scripts/version.py", "next", ok=True))

print("== G: no claims table; invalid notes under sh")
g = clone("c-sh", prepare=False)
before = snapshot(g)
show("just release, no claims table", sh(g, "just", "release", ok=True))
sh(g, sys.executable, str(PREP), str(g), "0.19.1", "invalid")
show(
    "just --shell sh release, invalid notes",
    sh(g, "just", "--shell", "sh", "--shell-arg", "-cu", "release", ok=True),
)
sh(g, sys.executable, str(PREP), str(g), "0.19.1", "valid")
show(
    "just --shell sh notes-file, valid notes",
    sh(g, "just", "--shell", "sh", "--shell-arg", "-cu", "notes-file", ok=True),
)
print("    version files unchanged:", before == snapshot(g))
