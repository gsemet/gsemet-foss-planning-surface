"""Build the documentation of one revision on one Python version, in the scratch clone.

Usage: python build.py <base|head> <3.12|3.13>

The clone is <work>/scratch/r. Both revisions are built at that same path, so that no
difference between two sites comes from the folder. The site is copied to
<work>/scratch/site/<python>-<rev> and the log to <work>/verifier/build-<rev>-py<python>.log.
"""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

SHAS = {
    "base": "6d01bc2b8d37083a4e4d39cdec66dce023d687cd",
    "head": "b4d4682c15c6b96b2e1276d31b1a1b7592b4367b",
}
SOURCE = str(Path.home() / "Projets/okf-schema")
WORK = Path(__file__).resolve().parents[1]
REPO = WORK / "scratch" / "r"


def force_remove(function, path, _error) -> None:
    os.chmod(path, stat.S_IWRITE)
    function(path)


def main() -> int:
    rev, python = sys.argv[1], sys.argv[2]
    env = {**os.environ, "UV_PYTHON": python}
    env.pop("VIRTUAL_ENV", None)
    log = (WORK / "verifier" / f"build-{rev}-py{python}.log").open("w", encoding="utf-8")

    def run(*command: str, cwd: Path = REPO) -> int:
        log.write("$ " + " ".join(command) + "\n")
        result = subprocess.run(
            command,
            cwd=cwd,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        log.write(result.stdout + result.stderr + f"[exit {result.returncode}]\n")
        log.flush()
        print(f"$ {' '.join(command)} -> {result.returncode}")
        return result.returncode

    def must(*command: str, cwd: Path = REPO) -> None:
        if run(*command, cwd=cwd):
            print((WORK / "verifier" / f"build-{rev}-py{python}.log").read_text("utf-8")[-4000:])
            raise SystemExit(1)

    if not REPO.exists():
        REPO.parent.mkdir(parents=True, exist_ok=True)
        must("git", "clone", "--no-checkout", "-c", "core.longpaths=true", SOURCE, str(REPO), cwd=WORK)
    must("git", "checkout", "--force", "--detach", SHAS[rev])
    for folder in ("docs/_build", "dist"):
        shutil.rmtree(REPO / folder, onexc=force_remove) if (REPO / folder).exists() else None
    print("docs/_build exists before the build:", (REPO / "docs/_build").exists())
    must("git", "rev-parse", "HEAD")
    must("git", "lfs", "ls-files")
    must("uv", "sync", "--locked", "--python", python, "--all-groups", "--all-extras")
    must(
        "uv",
        "run",
        "--no-sync",
        "--",
        "python",
        "-c",
        "import platform, importlib.metadata as m, docutils, sphinx;"
        "print('python', platform.python_version());"
        "print('imported docutils', docutils.__version__, 'sphinx', sphinx.__version__);"
        "print('myst-parser', m.version('myst-parser'), 'markdown-it-py', m.version('markdown-it-py'),"
        "'mdit-py-plugins', m.version('mdit-py-plugins'), 'furo', m.version('furo'))",
    )
    must("just", "docs")
    site = WORK / "scratch" / "site" / f"{python}-{rev}"
    if site.exists():
        shutil.rmtree(site, onexc=force_remove)
    shutil.copytree(REPO / "docs/_build/html", site)
    must("git", "status", "--porcelain")
    log.close()
    text = (WORK / "verifier" / f"build-{rev}-py{python}.log").read_text("utf-8")
    for line in text.splitlines():
        if any(k in line for k in ("imported", "myst-parser ", "python 3", "build succeeded", "uv.toml", "WARNING", "warning:", "Running Sphinx")):
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
