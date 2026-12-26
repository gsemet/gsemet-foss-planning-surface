"""C2 and the before/after: the same folders given to the base's `init` and to the head's. The base
is the base branch's own checkout, read only: its sources on PYTHONPATH, no bytecode written."""

import shutil
import subprocess
import sys
import time

from fixtures import make
from h import ROOT, clean, env, git, write

BASE = __import__("pathlib").Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-692")
HEAD = __import__("pathlib").Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-694")
SHA = {"base": BASE, "head": HEAD}
s = ROOT / "s"


def run(side: str, *args: object) -> str:
    tree = SHA[side]
    e = env()
    e["PYTHONPATH"] = str(tree / "skills/chantier/scripts/cli/src")
    r = subprocess.run(
        [sys.executable, "-B", "-m", "chantier", "--skill", str(tree / "skills/chantier"), *map(str, args)],
        cwd=s,
        env=e,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    out = clean(f"{r.stdout}{r.stderr}-> exit {r.returncode}")
    return out.replace("chantier.worktrees/batch-37-CR-692", "<worktree>")


def remove(folder) -> None:
    for _ in range(100):  # the running planning sync may hold the folder for a moment
        try:
            shutil.rmtree(folder)
            return
        except PermissionError:
            time.sleep(0.3)
    shutil.rmtree(folder)


def both(label: str, name: str, *args: str) -> None:
    project = s / "projects" / name
    out = {}
    for side in ("base", "head"):
        out[side] = run(side, "--project", project, "init", *args)
        remove(project)
    print(f"### {label}")
    print("--- base\n" + out["base"])
    print("--- head\n" + out["head"])
    print("same output:", out["base"] == out["head"], "\n")


for side in ("base", "head"):
    e = env()
    e["PYTHONPATH"] = str(SHA[side] / "skills/chantier/scripts/cli/src")
    r = subprocess.run(
        [sys.executable, "-B", "-c", "import chantier; print(chantier.__file__)"],
        env=e,
        cwd=s,
        capture_output=True,
        text=True,
    )
    sha = git("-C", SHA[side], "rev-parse", "HEAD", cwd=s, quiet=True).strip()
    print(side, sha, "imports", clean(r.stdout.strip()))

both("no remote, nothing at checkout.yml's path", "r1")

git("init", "-q", "r2", cwd=ROOT, check=False, quiet=True)
both("no remote, a repository at that path with no origin", "r2")

both("a remote, clone missing", "r3", "--remote", str(ROOT / "r3.git"))

git("init", "--bare", "-q", "r4.git", cwd=ROOT, quiet=True)
git("clone", "-q", ROOT / "r4.git", "r4", cwd=ROOT, quiet=True)
write(ROOT / "r4", {"AGENTS.md": "# AGENTS.md\n"})
both("a remote, clone present, no .agents/changes", "r4", "--remote", str(ROOT / "r4.git"))

make("r5")
both("a remote, clone present with a CR in .agents/changes", "r5", "--remote", str(ROOT / "r5.git"))

print("### migrate on the base")
print(run("base", "--project", s / "projects" / "r5", "migrate"))
