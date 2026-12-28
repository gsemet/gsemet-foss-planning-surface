"""`reset.py <checkout> <test root>`: starts that checkout's board on a small project of the test
surface, then opens clients that ask for a large file and close with a reset, and counts what the
board prints. The board is stopped by `board.stop`, else by its own handle."""

from __future__ import annotations

import os
import re
import socket
import struct
import subprocess
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

checkout, root = (Path(a).resolve() for a in sys.argv[1:3])
small = root / "surface" / "projects" / "p1"
env = {**os.environ, "HOME": str(root / "home"), "USERPROFILE": str(root / "home")}
env |= {"CHANTIER_HOST": "claude", "CLAUDE_CODE_ENTRYPOINT": "claude-desktop"}
for name in ("CHANTIER_ROOT", "CHANTIER_BATCH", "COPILOT_CLI", "AI_AGENT", "CHANTIER_SKILL_DIR"):
    env.pop(name, None)
log = root / "board-reset.log"
sink = log.open("w", encoding="utf-8")
board = subprocess.Popen(
    [str(checkout / ".venv/Scripts/python.exe"), "-B", "-u", "-c",
     "import sys; from chantier.cli import main; sys.exit(main(sys.argv[1:]))",
     "--project", str(small), "board", "--port", "0", "--stop-idle"],
    cwd=small, env=env, stdout=sink, stderr=subprocess.STDOUT,
)
try:
    link, began = None, time.monotonic()
    while link is None:
        assert board.poll() is None and time.monotonic() - began < 120, log.read_text()
        time.sleep(0.2)
        link = re.search(r":(\d+)/\?k=([\w-]+)", log.read_text(encoding="utf-8"))
    port, key = int(link[1]), link[2]
    ask = (
        f"GET /api/board HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n"
        f"X-Chantier-Board-Key: {key}\r\n\r\n"
    ).encode()
    failed: Counter[str] = Counter()
    for n in range(300):
        try:
            s = socket.create_connection(("127.0.0.1", port), timeout=3)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("hh", 1, 0))
            s.sendall(ask)
            if n % 2:
                s.recv(100)
            s.close()  # a reset, not a clean end
        except OSError as e:
            failed[type(e).__name__] += 1
            if failed.total() >= 20:
                break
        time.sleep(0.01)
    time.sleep(3)
    print("clients that sent:", n + 1, "their errors:", dict(failed))
    probe = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/board", headers={"X-Chantier-Board-Key": key}
    )
    try:
        with urllib.request.urlopen(probe, timeout=15) as answer:
            print("a new client afterwards:", answer.status)
    except OSError as e:
        print("a new client afterwards: refused or unanswered:", type(e).__name__)
    print("board process still running:", board.poll() is None)
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/v1/call/board.stop", data=b"{}", method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        print("board.stop:", answer.status)
    board.wait(timeout=30)
    print("exit", board.returncode)
finally:
    if board.poll() is None:
        board.kill()
        print("board killed by its own handle")
    sink.close()
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    kinds = Counter(
        line for line in lines
        if re.match(r"(Exception in callback|Accept failed|board: an accept|\w+Error:|OSError)", line)
    )
    for line, count in kinds.items():
        print(count, line.encode("ascii", "replace").decode())
    print("lines of output:", len(lines))
