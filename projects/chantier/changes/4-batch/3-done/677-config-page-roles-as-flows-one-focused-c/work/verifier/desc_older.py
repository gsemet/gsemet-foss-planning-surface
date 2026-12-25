"""What an older chantier (the PR's base) does with a `newest-opus` entry, on each host.

usage: python desc_older.py
Extracts the base's tree into a new scratch folder, then runs its CLI on the scratch demo project.
"""

from __future__ import annotations

import io
import shutil
import subprocess
import sys
import tarfile

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import scratch

BASE = "938b345fb6a89da83161679f8848bdc0daa7d04a"
OUT = scratch.SCRATCH / "desc-base"


def run(args: list[str], env: dict[str, str]) -> None:
    done = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(scratch.HEAD), "python", *args],
        cwd=scratch.SURFACE, env=env, capture_output=True, encoding="utf-8", errors="replace",
    )
    print("$ python", " ".join(args).replace(str(scratch.PROJECT), "<scratch>/shop-api"))
    print((done.stdout + done.stderr).replace(str(scratch.SCRATCH), "<scratch>").strip())
    print("exit", done.returncode)


def main() -> None:
    OUT.mkdir()
    tar = subprocess.run(
        ["git", "-C", str(scratch.HEAD), "archive", BASE], check=True, capture_output=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as held:
        held.extractall(OUT, filter="data")
    scratch.make()
    env = scratch.env() | {
        "PYTHONPATH": str(OUT / "skills" / "chantier" / "scripts" / "cli" / "src"),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    run(["-c", "import chantier, sys; print('desc-base' in chantier.__file__)"], env)
    for host in ("claude", "copilot", "t3code"):
        (scratch.PROJECT / "chantier.yaml").write_text(
            f"hosts:\n  {host}:\n    roles:\n      coder:\n        model: newest-opus\n",
            encoding="utf-8",
        )
        print(f"--- {host}: coder.model newest-opus")
        run(["-m", "chantier", "--project", str(scratch.PROJECT), "models", "coder", "--host", host], env)
    for gone in (scratch.SURFACE, scratch.ORIGIN, scratch.HOME, OUT):
        shutil.rmtree(gone, onexc=scratch._writable)


if __name__ == "__main__":
    main()
