# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier (CR-624): the real `chantier serve` on a scratch surface, stopped while clients are
still connected. argv[1]: the head worktree; argv[2]: the tree served (the head, or the base);
argv[3]: `stop` (server.stop) or `restart` (`serve --restart` takes the board over).
The board's key is never printed or written."""

from __future__ import annotations

import base64
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "probe"))
import probe_lib as lib  # noqa: E402

head, tree, mode = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
lib.TREE = tree  # `surface()` copies this tree's docs/demo
env = dict(lib.ENV)
if tree == head:
    CLI = ["uv", "run", "--no-sync", "--project", str(head), "chantier"]
else:  # the base's sources before the head's editable install
    env["PYTHONPATH"] = str(tree / "skills/chantier/scripts/cli/src")
    CLI = [str(head / ".venv/Scripts/chantier.exe")]
lib.ENV, lib.UV = env, CLI
HOME_PATH = os.path.expanduser("~")


def clean(text: str) -> str:
    text = re.sub(r"([?&#]k=|key=)[A-Za-z0-9_\-]{16,}", r"\1<key>", text)
    for form in (HOME_PATH, HOME_PATH.replace("\\", "/")):
        text = text.replace(form, "~")
    return text.replace(Path(HOME_PATH).name, "user")


class Board:
    def __init__(self, *extra: str) -> None:
        self.out: list[tuple[float, str]] = []
        self.ready = threading.Event()
        self.url = self.key = ""
        self.port = 0
        self.proc = subprocess.Popen(
            [*CLI, "serve", "--host", "127.0.0.1", "--port", "0", *(extra or ("--stop-idle",))],
            cwd=lib.LIVE, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", errors="replace",
        )
        threading.Thread(target=self._read, daemon=True).start()
        if not self.ready.wait(200 if "--restart" in extra else 90):
            raise RuntimeError(clean("".join(x for _, x in self.out)))

    def _read(self) -> None:
        for line in self.proc.stdout:
            self.out.append((time.monotonic(), line))
            found = re.match(r"board on (\S+) over", line)
            if found and not self.url:
                self.url = found[1]
                parts = urlsplit(self.url)
                self.port = parts.port
                self.key = next(iter(parse_qs(parts.query).values()))[0]
                self.ready.set()

    def request(self, head_line: str, body: bytes = b"", timeout: float = 40) -> socket.socket:
        sock = socket.create_connection(("127.0.0.1", self.port), timeout=timeout)
        head_text = f"{head_line}\r\nHost: x\r\nX-Chantier-Board-Key: {self.key}\r\n"
        if body:
            head_text += f"Content-Type: application/json\r\nContent-Length: {len(body)}\r\n"
        sock.sendall(head_text.encode() + b"\r\n" + body)
        return sock

    def call(self, op: str, args: dict) -> tuple[int, dict]:
        sock = self.request(f"POST /api/v1/call/{op} HTTP/1.1\r\nConnection: close", json.dumps(args).encode())
        data = b""
        while chunk := sock.recv(65536):
            data += chunk
        sock.close()
        return int(data.split()[1]), json.loads(data.split(b"\r\n\r\n", 1)[1] or b"{}")


def pid_of() -> int | None:
    record = json.loads((lib.LIVE / ".git" / "chantier" / "server.json").read_text(encoding="utf-8"))
    return (record.get("server") or {}).get("pid")


def frame(payload: dict) -> bytes:
    data = json.dumps(payload).encode()
    if len(data) < 126:
        head_bytes = bytes([0x81, 0x80 | len(data)])
    else:
        head_bytes = bytes([0x81, 0x80 | 126]) + len(data).to_bytes(2, "big")
    return head_bytes + bytes(4) + data  # a zero mask


def websocket(board: Board, hello: bool = True, rcvbuf: int | None = None) -> socket.socket:
    sock = socket.socket()
    if rcvbuf:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, rcvbuf)
    sock.settimeout(40)
    sock.connect(("127.0.0.1", board.port))
    nonce = base64.b64encode(os.urandom(16)).decode()
    sock.sendall(
        (
            "GET /api/v1/ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
            f"Sec-WebSocket-Version: 13\r\nSec-WebSocket-Key: {nonce}\r\n"
            f"X-Chantier-Board-Key: {board.key}\r\n\r\n"
        ).encode()
    )
    answer = b""
    while b"\r\n\r\n" not in answer:
        answer += sock.recv(4096)
    if hello:
        sock.sendall(frame({"t": "hello", "protocol": 1, "client": "verifier"}))
        while b"welcome" not in answer:
            answer += sock.recv(4096)
    return sock


def poller(board: Board, log: list[tuple[float, str]]) -> None:
    """A long-poll client that polls again after each answer, until the board refuses."""
    rev = None
    while True:
        try:
            body = json.dumps({"subs": [{"key": "b", "topic": "board", "args": {}, "rev": rev}]}).encode()
            sock = board.request("POST /api/v1/poll HTTP/1.1\r\nConnection: close", body)
            data = b""
            while chunk := sock.recv(65536):
                data += chunk
            sock.close()
            got = json.loads(data.split(b"\r\n\r\n", 1)[1])
            events = got.get("events", got.get("data", {}).get("events", [])) if isinstance(got, dict) else []
            if events:
                rev = events[-1]["rev"]
            log.append((time.monotonic(), f"answered {data.split()[1].decode()}"))
        except Exception as e:  # noqa: BLE001
            log.append((time.monotonic(), type(e).__name__))
            return


def connect_clients(board: Board) -> tuple[list, list[list[tuple[float, str]]]]:
    kept: list = []
    logs: list[list[tuple[float, str]]] = []
    for _ in range(15):  # with the pages, up to MAX_POLLS
        log: list[tuple[float, str]] = []
        logs.append(log)
        threading.Thread(target=poller, args=(board, log), daemon=True).start()
    # a WebSocket that reads nothing more, with many answers queued for it
    deaf = websocket(board, rcvbuf=4096)
    for n in range(600):
        deaf.sendall(frame({"t": "call", "id": f"c{n}", "op": "board.get", "args": {}}))
    kept.append(deaf)
    kept.append(websocket(board))  # reads nothing after `welcome`, little queued
    kept.append(websocket(board, hello=False))  # never says hello
    stalled = socket.create_connection(("127.0.0.1", board.port))
    stalled.sendall(
        f"POST /api/v1/call/backlog.new HTTP/1.1\r\nHost: x\r\nX-Chantier-Board-Key: {board.key}\r\n"
        "Content-Type: application/json\r\nContent-Length: 500\r\n\r\n{".encode()
    )
    kept.append(stalled)  # a POST whose body never ends
    half = socket.create_connection(("127.0.0.1", board.port))
    half.sendall(b"GET / HT")
    kept.append(half)
    kept.append(socket.create_connection(("127.0.0.1", board.port)))  # says nothing
    slow = socket.socket()
    slow.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
    slow.connect(("127.0.0.1", board.port))
    slow.sendall(f"GET /?key={board.key} HTTP/1.1\r\nHost: x\r\n\r\n".encode() * 200)
    kept.append(slow)  # asks for many pages, reads none
    return kept, logs


def git(*args: str, repo: Path) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout.strip()


def say(text: str) -> None:
    print(clean(text), flush=True)


lib.surface()
git_config = [("user.name", "demo"), ("user.email", "demo@example.com")]  # the writer commits as the repository's user
for name, value in git_config:
    subprocess.run(["git", "-C", str(lib.LIVE), "config", name, value], check=True)
say(f"tree served: {'head' if tree == head else 'base'}; mode: {mode}")
found = subprocess.run(
    [str(head / ".venv/Scripts/python.exe"), "-c", "import chantier; print(chantier.__file__)"],
    env=env, capture_output=True, text=True, cwd=lib.LIVE,
).stdout.strip()
say(f"chantier imported from: {found}")
board = Board()
old_pid = pid_of()
say("start lines name the writer: " + str([x.strip()[:90] for _, x in board.out if x.startswith("writer")]))
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    pages = []
    for _ in range(2):  # two pages left open through the stop
        page = browser.new_context().new_page()
        sep = "&" if "?" in board.url else "?"
        page.goto(f"{board.url.split('#')[0]}{sep}p=shop-api&v=inbox&lang=en")
        pages.append(page)
    time.sleep(3)
    kept, polls = connect_clients(board)
    time.sleep(20)  # the deaf socket's answers are queued, the polls are held
    before = git("rev-parse", "main", repo=lib.SCRATCH / "origin.git")
    status, answer = board.call("backlog.new", {"project": "shop-api", "slug": "verifier-last-cycle", "text": "written just before the stop"})
    say(f"backlog.new just before the stop: {status}")
    say(f"origin/main holds the new item before the stop: {'verifier-last-cycle' in git('ls-tree', '-r', '--name-only', 'main', repo=lib.SCRATCH / 'origin.git')}")
    second = None
    start, wall = time.monotonic(), time.time()
    if mode == "stop":
        status, answer = board.call("server.stop", {})
        say(f"server.stop: {status} {answer.get('data', answer)}")
    else:
        try:
            second = Board("--restart")
            say(f"serve --restart: the new board announced after {time.monotonic() - start:.2f} s")
            say("".join(line for _, line in second.out[:2]).strip())
        except RuntimeError as e:
            say(f"serve --restart gave up after {time.monotonic() - start:.2f} s: {str(e).strip()[:400]}")
    try:
        code = board.proc.wait(timeout=45)
        say(f"old board process exited {code} {time.monotonic() - start:.2f} s after the stop was asked")
        stayed = False
    except subprocess.TimeoutExpired:
        stayed = True
        say("old board process STILL RUNNING 45 s after the stop was asked; ending my own tree")
        subprocess.run(["taskkill", "/PID", str(board.proc.pid), "/T", "/F"], capture_output=True)
        board.proc.wait(timeout=30)
    names = git("ls-tree", "-r", "--name-only", "main", repo=lib.SCRATCH / "origin.git")
    after = git("rev-parse", "main", repo=lib.SCRATCH / "origin.git")
    say(f"origin/main moved: {before != after}; holds the new item: {'verifier-last-cycle' in names}")
    if before != after:
        say(f"last commit on origin made {int(git('log', '-1', '--format=%ct', 'main', repo=lib.SCRATCH / 'origin.git')) - wall:.0f} s after the stop was asked: {git('log', '-1', '--format=%s', 'main', repo=lib.SCRATCH / 'origin.git')}")
    if mode == "stop":
        record = json.loads((lib.LIVE / ".git" / "chantier" / "server.json").read_text(encoding="utf-8"))
        say(f"server.json entries after: {sorted(record)}")
        with socket.socket() as s:
            s.settimeout(3)
            say(f"port silent: {s.connect_ex(('127.0.0.1', board.port)) != 0}")
        if not stayed:  # the surface's lock is free: a new board starts and serves
            second = Board()
            say(f"a new board starts over the same surface: pid changed {pid_of() != old_pid}")
    elif second is not None:
        say(f"server.json names the new board: {pid_of() != old_pid}")
    ended = sorted({log[-1][1] for log in polls if log})
    say(f"the {len(polls)} long-poll clients ended on: {ended}")
    say("--- old board's output after its start lines:")
    for at, line in board.out:
        if at >= start:
            say(f"  +{at - start:5.2f}s {line.rstrip()[:200]}")
    for sock in kept:
        sock.close()
    browser.close()
if second is not None:
    second.call("server.stop", {})
    say(f"the second board stopped by server.stop: exit {second.proc.wait(timeout=60)}")
