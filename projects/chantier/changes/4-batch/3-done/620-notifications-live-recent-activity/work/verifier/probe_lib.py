"""Verifier probe helpers (CR-620): a copy of docs/demo/ in work/scratch, served by the CLI of the
worktree at the head. The board key stays in memory: it is never printed or written."""

from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
CR = HERE.parent.parent
SCRATCH = CR / "work" / "scratch"
TREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-620")
LIVE = SCRATCH / "live"
HOME = SCRATCH / "home"

ENV = {
    **{k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV" and not k.startswith("CHANTIER")},
    "HOME": str(HOME),
    "USERPROFILE": str(HOME),
    "CHANTIER_CONFIG_HOME": str(HOME / "config"),
    "CHANTIER_ROOT": str(LIVE),
    "CHANTIER_CLAUDE_PROJECTS": str(HOME / "no-transcripts"),
    "PYTHONUTF8": "1",
}
UV = ["uv", "run", "--no-sync", "--project", str(TREE), "chantier"]
GIT = ["git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com"]


def say(*a: object) -> None:
    print(*a, flush=True)


def surface() -> None:
    """A fresh copy of the demo, a git repository with a bare origin."""
    for p in (LIVE, HOME, SCRATCH / "origin.git"):
        if p.exists():
            shutil.rmtree(p, onexc=lambda f, path, e: (os.chmod(path, 0o700), f(path)))
    (HOME / "no-transcripts").mkdir(parents=True)
    shutil.copytree(TREE / "docs" / "demo", LIVE)
    run = lambda *c, cwd: subprocess.run(c, cwd=cwd, check=True, capture_output=True)  # noqa: E731
    run(*GIT, "init", "-q", "-b", "main", cwd=LIVE)
    run(*GIT, "add", "-A", cwd=LIVE)
    run(*GIT, "commit", "-q", "-m", "demo", cwd=LIVE)
    run(*GIT, "init", "-q", "--bare", "-b", "main", str(SCRATCH / "origin.git"), cwd=SCRATCH)
    run(*GIT, "remote", "add", "origin", str(SCRATCH / "origin.git"), cwd=LIVE)
    run(*GIT, "push", "-q", "-u", "origin", "main", cwd=LIVE)
    run(*GIT, "remote", "set-head", "origin", "main", cwd=LIVE)


def cli(*args: str, project: str = "shop-api", check: bool = True) -> str:
    done = subprocess.run(
        [*UV, "--project", str(LIVE / "projects" / project), *args],
        cwd=LIVE, env=ENV, capture_output=True, text=True, encoding="utf-8",
    )
    if check and done.returncode:
        raise RuntimeError(f"{args}: exit {done.returncode}: {done.stdout}{done.stderr}")
    return done.stdout + done.stderr


def note(text: str, cr: str = "CR-145") -> str:
    return cli("note", cr, text, "--batch", "batch-03", "--epoch", "1")


class Board:
    def __init__(self) -> None:
        self.port = 0
        self.proc: subprocess.Popen[str] | None = None
        self.url = self.base = self.key = ""

    def start(self) -> None:
        cmd = [*UV, "serve", "--host", "127.0.0.1", "--port", str(self.port), "--stop-idle"]
        self.proc = subprocess.Popen(
            cmd, cwd=LIVE, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8",
        )
        deadline = time.monotonic() + 90
        while time.monotonic() < deadline:
            line = self.proc.stdout.readline()
            if not line:
                break
            found = re.match(r"board on (\S+) over", line)
            if found:
                self.url = found[1]
                parts = urlsplit(self.url)
                self.port = parts.port
                self.base = f"{parts.scheme}://{parts.netloc}"
                self.key = next(iter(parse_qs(parts.query).values()))[0]
                threading.Thread(target=self.proc.stdout.read, daemon=True).start()
                say(f"[board] serving on {self.base} (launcher pid {self.proc.pid})")
                return
            say("[board]", line.rstrip())
        raise RuntimeError("the board did not print its address")

    def call(self, op: str, body: dict) -> dict:
        req = urllib.request.Request(
            f"{self.base}/api/v1/call/{op}", data=json.dumps(body).encode(), method="POST",
            headers={"Content-Type": "application/json", "X-Chantier-Board-Key": self.key},
        )
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.loads(res.read())

    def idea(self, slug: str, project: str = "shop-api") -> None:
        """A journal line: the board's `backlog.new` appends one `board@1` line."""
        self.call("backlog.new", {"project": project, "slug": slug, "text": f"probe {slug}"})

    def stop(self) -> None:
        if self.proc is None:
            return
        self.call("server.stop", {})
        try:
            self.proc.wait(timeout=90)
        except subprocess.TimeoutExpired:
            say(f"[board] did not exit after server.stop; ending my own process tree {self.proc.pid}")
            subprocess.run(["taskkill", "/PID", str(self.proc.pid), "/T", "/F"], check=False)
            self.proc.wait(timeout=30)
        with socket.socket() as s:
            s.settimeout(2)
            refused = s.connect_ex(("127.0.0.1", self.port)) != 0
        say(f"[board] stopped by server.stop: exit {self.proc.returncode}, port {self.port} silent={refused}")
        self.proc = None


FEED = '[data-scroll="activity"]'


def lines(page) -> list[str]:
    """Each line of the card, newest first, as one string."""
    return page.eval_on_selector_all(
        f"{FEED} li", "els => els.map(e => e.children.length ? [...e.children].map(c => c.innerText.trim().replace(/\\s+/g, ' ')).join(' | ') : e.innerText.trim())"
    )


def count(page, marker: str) -> int:
    return sum(1 for x in lines(page) if re.search(rf"(?<![\w-]){re.escape(marker)}(?![\w-])", x))


def wait_line(page, marker: str, timeout: float = 30.0) -> float:
    start = time.monotonic()
    while time.monotonic() - start < timeout:
        if count(page, marker):
            return time.monotonic() - start
        page.wait_for_timeout(200)
    raise AssertionError(f"{marker} did not appear in {timeout} s; top lines: {lines(page)[:4]}")


def check(what: str, ok: bool, detail: object = "") -> bool:
    say(("PASS " if ok else "FAIL ") + what + (f"  [{detail}]" if detail != "" else ""))
    if not ok:
        FAILED.append(what)
    return ok


FAILED: list[str] = []


def done() -> None:
    say("")
    say(f"RESULT: {len(FAILED)} failed", FAILED or "")
    sys.stdout.flush()
