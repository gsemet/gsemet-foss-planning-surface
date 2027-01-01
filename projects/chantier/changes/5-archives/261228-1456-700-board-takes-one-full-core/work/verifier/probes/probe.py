"""What the running Board shows, through its API, on the test surface: `probe.py <checkout>
<test root>`. It starts one board on port 0 (its own process handle), writes files, reports which
writes moved the `project` topic and how fast, compares a CR's "N files" with the disk and with
the panel's list, makes one accept fail, and stops the board with `board.stop`."""

from __future__ import annotations

import json
import os
import queue
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

from websockets.sync.client import connect

checkout, root = (Path(a).resolve() for a in sys.argv[1:3])
here = Path(__file__).resolve().parent
big = root / "surface" / "projects" / "big"
alpha = big / "changes" / "4-batch" / "2-actives" / "101-alpha"
env = {**os.environ, "HOME": str(root / "home"), "USERPROFILE": str(root / "home")}
env |= {"CHANTIER_HOST": "claude", "CLAUDE_CODE_ENTRYPOINT": "claude-desktop"}
for name in ("CHANTIER_ROOT", "CHANTIER_BATCH", "COPILOT_CLI", "AI_AGENT", "CHANTIER_SKILL_DIR"):
    env.pop(name, None)

trigger = root / "fail-accept"
trigger.unlink(missing_ok=True)
log = root / "board-probe.log"
sink = log.open("w", encoding="utf-8")
board = subprocess.Popen(
    [str(checkout / ".venv/Scripts/python.exe"), "-B", "-u", str(here / "serve.py"), str(trigger),
     "--project", str(big), "board", "--port", "0", "--stop-idle"],
    cwd=big, env=env, stdout=sink, stderr=subprocess.STDOUT,
)


def text() -> str:
    return log.read_text(encoding="utf-8")


class Client:
    def __init__(self) -> None:
        self.ws = connect(
            f"ws://127.0.0.1:{port}/api/v1/ws", compression=None,
            additional_headers={"X-Chantier-Board-Key": key}, max_size=None, legacy=True,
            open_timeout=10,
        )
        self.frames: queue.Queue[tuple[float, dict]] = queue.Queue()
        self.send(t="hello", protocol=1, client="probe/1")
        threading.Thread(target=self.read, daemon=True).start()
        assert self.next("welcome", 60)

    def read(self) -> None:
        try:
            while True:
                got = json.loads(self.ws.recv())
                self.frames.put((time.monotonic(), got))
        except Exception:  # closed
            pass

    def send(self, **frame: object) -> None:
        self.ws.send(json.dumps(frame))

    def next(self, kind: str, wait: float) -> tuple[float, dict] | None:
        end = time.monotonic() + wait
        while (left := end - time.monotonic()) > 0:
            try:
                at, got = self.frames.get(timeout=left)
            except queue.Empty:
                return None
            if got.get("t") == kind:
                return at, got
        return None

    def call(self, op: str, **args: object) -> dict:
        self.send(t="call", id=op, op=op, args=args)
        got = self.next("result", 400)
        assert got and got[1]["ok"], got
        return got[1]["data"]

    def drain(self) -> None:
        while not self.frames.empty():
            self.frames.get()


try:
    link = None
    began = time.monotonic()
    while link is None:
        assert board.poll() is None and time.monotonic() - began < 120, text()
        time.sleep(0.2)
        link = re.search(r":(\d+)/\?k=([\w-]+)", text())
    port, key = int(link[1]), link[2]
    ws = Client()
    ids = {p.get("name", p["id"]): p["id"] for p in ws.call("board.get")["projects"]}
    pid = ids["big"]
    ws.send(t="sub", id="p", topic="project", args={"project": pid})
    assert ws.next("event", 60)
    time.sleep(8)
    ws.drain()

    def step(label: str, act: object, wait: float = 8.0) -> None:
        ws.drain()
        start = time.monotonic()
        act()
        done = time.monotonic()
        got = ws.next("event", wait)
        said = f"event {got[0] - done:+.2f} s after the last write" if got else f"no event in {wait:.0f} s"
        print(f"{label}: {said}", flush=True)
        time.sleep(2)

    scratch = alpha / "work" / "scratch" / "probe-new.txt"
    gatelog = alpha / "work" / "gates" / "scenario.log"
    newgate = alpha / "work" / "gates" / "probe-unit.log"
    doc = alpha / "03-change-spec.md"
    held_lease = alpha.parents[1] / ".lease-hold.CR-101.run"

    def append(path: Path) -> None:
        with path.open("a", encoding="utf-8") as f:
            f.write("probe\n")

    def held(path: Path, seconds: int) -> None:
        with path.open("a", encoding="utf-8") as f:
            for _ in range(seconds):
                f.write("a line\n")
                f.flush()
                time.sleep(1)

    step("scratch: new file", lambda: append(scratch))
    step("scratch: file modified", lambda: append(scratch))
    step("scratch: file deleted", scratch.unlink)
    step("gate log: held open, grows 7 s, then closed", lambda: held(gatelog, 7))
    step("gate log: append and close", lambda: append(gatelog))
    step("gate folder: a file appears", lambda: append(newgate))
    step("gate folder: that file goes", newgate.unlink)
    step("CR document written", lambda: append(doc))
    step("CR document held open 4 s, then closed", lambda: held(doc, 4))
    step("lease hold file appears", lambda: append(held_lease))
    held_lease.unlink()
    time.sleep(3)

    folder = alpha.relative_to(big / "changes").as_posix()

    def figure() -> int:
        state = ws.call("project.state", project=pid)
        crs = state["batch"]["crs"]
        return next(c["files"] for c in crs if c["cr"] == "CR-101")

    def disk() -> tuple[int, int]:
        every = [p.relative_to(alpha).as_posix() for p in alpha.rglob("*") if p.is_file()]
        return len(every), sum(1 for p in every if p.startswith("work/scratch/"))

    print(f"card figure {figure()}", flush=True)
    asked_tree = time.monotonic()
    listed = [f["path"] for f in ws.call("project.tree", project=pid, path=folder)["files"]]
    in_scratch = sum(1 for p in listed if p.startswith(f"{folder}/work/scratch/"))
    print(f"panel list read in {time.monotonic() - asked_tree:.0f} s", flush=True)
    total, mine = disk()
    print(f"CR-101 files on disk {total}, of them scratch {mine}")
    print(f"card figure {figure()}; panel list {len(listed)}, of them scratch {in_scratch}; "
          f"panel head (list less scratch) {len(listed) - in_scratch}")

    before = len(text().splitlines())
    trigger.write_text("x", encoding="utf-8")
    socket.create_connection(("127.0.0.1", port), timeout=10).close()  # takes the pending accept
    time.sleep(1)
    socket.create_connection(("127.0.0.1", port), timeout=10).close()  # its accept fails
    time.sleep(3)
    print("trigger consumed:", not trigger.exists())
    print("board lines after the failed accept:", text().splitlines()[before:])
    new = Client()
    print("new client served on the same port:", bool(new.call("board.get")["projects"]))
    new.ws.close()
    step("after the failed accept, the socket opened before: CR document written", lambda: append(doc))

    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/v1/call/board.stop", data=b"{}", method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=10) as answer:
        print("board.stop:", answer.status)
    asked = time.monotonic()
    board.wait(timeout=30)
    print(f"board ended, exit {board.returncode}, {time.monotonic() - asked:.1f} s after the stop")
    with socket.socket() as taken:
        taken.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        taken.bind(("127.0.0.1", port))
    print("port free after the stop: True")
    print("tracebacks in the board's output:", "Traceback" in text())
finally:
    if board.poll() is None:  # this run's own board, by its handle
        board.kill()
        print("board killed by its own handle")
    sink.close()
