"""What the reverted chantier (the PR's base) does with a `newest@1` journal line.

usage: python desc_revert.py
Extracts the base's tree into a new scratch folder, then reads one such line with its journal module.
"""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tarfile

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import scratch

BASE = "938b345fb6a89da83161679f8848bdc0daa7d04a"
OUT = scratch.SCRATCH / "desc-revert"

PROBE = """
from chantier.forge import journal
line = {"v": 2, "seq": 1, "t": "2026-12-25T00:00:00Z", "type": "newest@1", "source": "cli",
        "audience": ["project"], "wakes": True}
read, status = journal._effective(line)
print("base tree:", "desc-revert" in journal.__file__)
print("published:", "newest@1" in journal.PUBLISHED)
print("status:", status, "audience:", read["audience"])
print("waking:", journal.waking(read), "for project:", journal.for_subscription(read, ["project"]))
"""


def main() -> None:
    OUT.mkdir()
    tar = subprocess.run(
        ["git", "-C", str(scratch.HEAD), "archive", BASE], check=True, capture_output=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as held:
        held.extractall(OUT, filter="data")
    env = dict(os.environ) | {
        "PYTHONPATH": str(OUT / "skills" / "chantier" / "scripts" / "cli" / "src"),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    env.pop("VIRTUAL_ENV", None)
    done = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(scratch.HEAD), "python", "-c", PROBE],
        cwd=OUT, env=env, capture_output=True, encoding="utf-8", errors="replace",
    )
    print((done.stdout + done.stderr).strip())
    print("exit", done.returncode)
    shutil.rmtree(OUT, onexc=scratch._writable)


if __name__ == "__main__":
    main()
