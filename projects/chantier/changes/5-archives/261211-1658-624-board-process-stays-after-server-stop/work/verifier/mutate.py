"""Verifier (CR-624): the head's sources put in the scratch base worktree, one part of the fix
removed at a time, then the stop tests run against it. argv[1]: the head worktree, argv[2]: the
scratch worktree."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

head, scratch = Path(sys.argv[1]), Path(sys.argv[2])
CLI = Path("skills/chantier/scripts/cli")
FILES = [
    CLI / "src/chantier/board" / name for name in ("app.py", "api/push.py", "api/times.py")
] + [CLI / "tests" / name for name in ("test_server_stop.py", "test_server_api_ws.py")]
APP = scratch / CLI / "src/chantier/board/app.py"

MUTATIONS = {
    "none (the head)": None,
    "no timeout_graceful_shutdown": (
        "        timeout_graceful_shutdown=times.STOP_GRACE_S,\n",
        "",
    ),
    "no push.release()": ("                ctx.push.release()\n", "                pass\n"),
    "closes not bounded": (
        "                await asyncio.wait_for(closes, times.STOP_GRACE_S)\n",
        "                await closes\n",
    ),
}

env = {
    **os.environ,
    "PYTHONPATH": str(scratch / CLI / "src"),
    "PYTHONDONTWRITEBYTECODE": "1",
}
for name, change in MUTATIONS.items():
    for file in FILES:
        shutil.copyfile(head / file, scratch / file)
    if change:
        text = APP.read_text(encoding="utf-8")
        assert text.count(change[0]) == 1, name
        APP.write_text(text.replace(*change), encoding="utf-8", newline="")
    done = subprocess.run(
        [
            str(head / ".venv/Scripts/python.exe"), "-m", "pytest", str(CLI / "tests/test_server_stop.py"),
            str(CLI / "tests/test_server_api_ws.py") + "::test_the_boards_server_bounds_its_graceful_shutdown",
            "-q", "-p", "no:cacheprovider",
        ],
        cwd=scratch, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    kept = [x for x in done.stdout.splitlines() if x.startswith("FAILED") or " passed" in x or " failed" in x]
    print(f"== {name}: exit {done.returncode}")
    for line in kept:
        print("  ", line.replace("skills/chantier/scripts/cli/tests/", ""))
