"""CR-555 verifier: the real flow. Run with the head worktree's python.

usage: real_flow.py <spawn|popen> <throwaway repo> <head worktree>

A stand-in watcher (a python process) starts the real board (`uv run --no-sync --project <head>
chantier serve`) in the throwaway repo, through `feed.spawn` (spawn) or a direct `Popen` with the
same flags (popen, the control). The board's PID is read from the repo's `.git/chantier/server.json`;
the stand-in's whole tree is then ended by parent PID (psutil, children recursively, then it), as
the host's Monitor does; the board's PID is checked, and `chantier webui` is run in the repo.
Every process is stopped by its recorded PID at the end; no process is stopped by name.
"""

from __future__ import annotations

import contextlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import psutil

way, repo, head = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
SERVE = ["uv", "run", "--no-sync", "--project", head, "chantier", "serve"]

STANDIN = (
    "import subprocess, sys, time\n"
    "from pathlib import Path\n"
    "from chantier.hub import feed\n"
    "argv = sys.argv[2:]\n"
    "if sys.argv[1] == 'spawn':\n"
    "    pid = feed.spawn(argv, Path.cwd())\n"
    "else:\n"
    "    flags = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW\n"
    "    n = subprocess.DEVNULL\n"
    "    pid = subprocess.Popen(argv, cwd=Path.cwd(), stdin=n, stdout=n, stderr=n, close_fds=True,"
    " creationflags=flags).pid\n"
    "print(pid, flush=True)\n"
    "time.sleep(600)\n"
)


def alive(pid: int) -> bool:
    try:
        return psutil.Process(pid).status() != psutil.STATUS_ZOMBIE
    except psutil.NoSuchProcess:
        return False


def kill_tree(pid: int) -> list[int]:
    top = psutil.Process(pid)
    procs = [*top.children(recursive=True), top]
    for p in procs:
        with contextlib.suppress(psutil.NoSuchProcess):
            p.kill()
    return [p.pid for p in procs]


def board_pid() -> int | None:
    f = repo / ".git" / "chantier" / "server.json"
    if not f.exists():
        return None
    data = json.loads(f.read_text(encoding="utf-8"))
    entry = data.get("server") or {}
    return entry.get("pid")


standin = subprocess.Popen(
    [sys.executable, "-c", STANDIN, way, *SERVE], cwd=repo, stdin=subprocess.DEVNULL,
    stdout=subprocess.PIPE, text=True,
)
assert standin.stdout is not None
wrapper = int(standin.stdout.readline().strip())
print(f"way={way} stand-in pid={standin.pid} spawn returned (uv wrapper) pid={wrapper}")
deadline = time.monotonic() + 90
board = None
while time.monotonic() < deadline:
    board = board_pid()
    if board and alive(board):
        break
    time.sleep(0.5)
print(f"server.json board pid={board} alive={board is not None and alive(board)}")
sp = psutil.Process(board)
print(f"board chain: {[(a.pid, a.name()) for a in sp.parents()][:3]}; board parent pid={sp.ppid()} (uv wrapper {wrapper}); board cmdline tail={sp.cmdline()[-2:]}")
print("stand-in tree before kill:", [(p.pid, p.name()) for p in psutil.Process(standin.pid).children(recursive=True)])
killed = kill_tree(standin.pid)
print(f"tree kill of stand-in {standin.pid}: killed {killed}")
standin.wait(20)
time.sleep(3)
print(f"after tree kill: board {board} alive={alive(board)}; uv wrapper {wrapper} alive={alive(wrapper)}")
web = subprocess.run(
    ["uv", "run", "--no-sync", "--project", head, "chantier", "webui"], cwd=repo,
    capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
)
out = re.sub(r"(\?k=|key=|#)[A-Za-z0-9_\-]{8,}", r"\1<key redacted>", web.stdout + web.stderr)
print(f"chantier webui exit={web.returncode}:\n{out.strip()}")
# the webui may have started a board of its own when none ran: read the record again
after = board_pid()
print(f"server.json board pid after webui={after}")
for pid in {board, wrapper, after}:
    if pid and alive(pid):
        with contextlib.suppress(psutil.NoSuchProcess):
            for p in [*psutil.Process(pid).children(recursive=True), psutil.Process(pid)]:
                p.kill()
        print(f"stopped by recorded pid {pid}")
time.sleep(2)
print("end:", {p: alive(p) for p in {board, wrapper, after} if p})
