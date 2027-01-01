"""CR-702 full pass: every printing and silent cell of the progress link, by the real CLI of the
base (a detached worktree of origin/main) and of the head (the CR's worktree), on throwaway copies
of docs/demo. Keys and local paths are redacted in all output.

usage: python -I evidence.py <head worktree> <base worktree> <data folder> <section>...
"""

from __future__ import annotations

import http.client
import json
import os
import queue
import re
import shutil
import socket
import stat
import subprocess
import sys
import threading
import time
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HEAD_ROOT, BASE_ROOT, DATA = (Path(a).resolve() for a in sys.argv[1:4])
ROOTS = {"base": BASE_ROOT, "head": HEAD_ROOT}
PY = HEAD_ROOT / ".venv" / "Scripts" / "python.exe"
STRIPPED = ("T3CODE", "CLAUDE", "COPILOT", "CHANTIER", "AI_AGENT", "VIRTUAL_ENV", "PYTHON")
THREAD = "mcp:probe-thread"
T3_VAR = {"T3CODE_THREAD_ID": THREAD}
T3 = {"CHANTIER_HOST": "t3code"}
CELLS = {
    "t3-var": T3_VAR,
    "t3-env": T3,
    "claude-env": {"CHANTIER_HOST": "claude"},
    "claude": {"CLAUDECODE": "1", "CLAUDE_CODE_ENTRYPOINT": "cli"},
    "copilot": {"COPILOT_CLI": "1"},
    "none": {},
}
DECLARE = (
    "On its own line in your thread, write the address below alone and bare: copy it, never "
    "retype it, never give one as an example."
)
failures: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))
    if not ok:
        failures.append(label)


def rmtree(path: Path) -> None:
    def writable(func, target, _exc):
        os.chmod(target, stat.S_IWRITE)
        func(target)

    for _ in range(20):
        if not path.exists():
            return
        try:
            shutil.rmtree(path, onexc=writable)
        except OSError:
            time.sleep(0.5)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class World:
    def __init__(self, name: str, host: dict[str, str], extra_crs: int = 0, project="mobile-app"):
        self.data = DATA / name
        rmtree(self.data)
        self.data.mkdir(parents=True)
        self.keys: dict[str, str] = {}
        home = self.data / "h"
        (home / "c").mkdir(parents=True)
        self.port = free_port()
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith(STRIPPED)}
        env.update(
            HOME=str(home),
            USERPROFILE=str(home),
            CHANTIER_CONFIG_HOME=str(home / "c"),
            CHANTIER_CLAUDE_PROJECTS=str(home / "nt"),
            PYTHONUTF8="1",
            PYTHONDONTWRITEBYTECODE="1",
            PYTHONUNBUFFERED="1",
            UV_OFFLINE="1",
            GIT_AUTHOR_NAME="demo",
            GIT_AUTHOR_EMAIL="demo@example.com",
            GIT_COMMITTER_NAME="demo",
            GIT_COMMITTER_EMAIL="demo@example.com",
        )
        env.update(host)
        self.env = env
        self.surface = self.data / "s"
        shutil.copytree(HEAD_ROOT / "docs" / "demo", self.surface)
        if project != "mobile-app":
            (self.surface / "projects" / "mobile-app").rename(self.surface / "projects" / project)
        self.project = self.surface / "projects" / project
        ready = self.project / "changes" / "3-ready"
        (ready / "barcode-scan" / "03-change-spec.md").write_text(
            "# Barcode scan\n\nDo it.\n", encoding="utf-8"
        )
        self.ready = [ready / "barcode-scan"]
        for n in range(extra_crs):
            copy = ready / f"scan-{n:02d}"
            shutil.copytree(ready / "barcode-scan", copy)
            summary = json.loads((copy / "summary.json").read_text("utf-8"))
            summary["title"] = f"Scan case {n:02d}"
            summary.pop("origin", None)
            (copy / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
            self.ready.append(copy)
        # a board started with no option takes this port, on the default host 127.0.0.1
        (self.surface / "chantier.yaml").write_text(
            f"board:\n  port: {self.port}\n", encoding="utf-8"
        )
        self._repository(self.surface, self.data / "o.git")
        (self.project / ".repo").mkdir()
        self._repository(self.project / ".repo", self.data / "r.git")
        with (self.surface / ".git" / "info" / "exclude").open("a", encoding="utf-8") as f:
            f.write("\n.repo/\n.worktrees/\n")

    def _git(self, cwd: Path, *args: str) -> None:
        subprocess.run(
            ["git", "-c", "core.autocrlf=false", *args],
            cwd=cwd, env=self.env, check=True, capture_output=True,
        )

    def _repository(self, folder: Path, origin: Path) -> None:
        self._git(folder, "init", "-q", "-b", "main")
        self._git(folder, "add", "-A")
        self._git(folder, "commit", "-q", "--allow-empty", "-m", "demo")
        self._git(folder.parent, "init", "-q", "--bare", "-b", "main", str(origin))
        self._git(folder, "remote", "add", "origin", str(origin))
        self._git(folder, "push", "-q", "-u", "origin", "main")
        self._git(folder, "remote", "set-head", "origin", "main")

    # state

    def state_path(self) -> Path:
        return self.surface / ".git" / "chantier" / "board.json"

    def state(self) -> dict:
        try:
            return json.loads(self.state_path().read_text("utf-8"))
        except (OSError, ValueError):
            return {}

    def learn_keys(self) -> None:
        found = self.state()
        for field, name in (("key", "<private key>"), ("read_key", "<read key>")):
            if value := found.get(field):
                if value not in self.keys:
                    n = sum(x.startswith(name[:-1]) for x in self.keys.values())
                    self.keys[value] = name if not n else f"{name[:-1]} {n + 1}>"

    def redact(self, line: str) -> str:
        self.learn_keys()
        for value, name in self.keys.items():
            line = line.replace(value, name)
        line = re.sub(r"\?k=(?!<)[^&#\s\"']+", "?k=<key>", line)
        line = re.sub(r"\b(?!127\.0\.0\.1|0\.0\.0\.0)(\d{1,3}\.){3}\d{1,3}\b", "192.0.2.10", line)
        for folder, shown in (
            (self.data, "C:/demo"), (HEAD_ROOT, "<plugin>"), (BASE_ROOT, "<plugin>"),
            (DATA, "C:/demo-data"), (Path.home(), "C:/Users/demo"),
        ):
            for form in (str(folder), folder.as_posix(), str(folder).replace("\\", "\\\\")):
                line = re.sub(re.escape(form), shown, line, flags=re.I)
        return line

    # running

    def _command(self, side: str, args: list[str], extra: dict | None, project: bool):
        env = dict(self.env)
        env["PYTHONPATH"] = str(ROOTS[side] / "skills" / "chantier" / "scripts" / "cli" / "src")
        env.update(extra or {})
        command = [str(PY), "-B", "-m", "chantier"]
        if project:
            command += ["--project", str(self.project)]
        return command + args, env, self.project if project else self.surface

    def cli(self, side, *args, extra=None, project=True):
        command, env, cwd = self._command(side, list(args), extra, project)
        done = subprocess.run(
            command, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
            timeout=400,
        )
        self.learn_keys()
        return Result(self, list(args), done.returncode, done.stdout.splitlines(),
                      done.stderr.splitlines())

    def start(self, side, *args, extra=None, project=True, quiet_s=5.0, need="board on "):
        """A command that may keep running: its lines once it is quiet, the process left on."""
        command, env, cwd = self._command(side, list(args), extra, project)
        proc = subprocess.Popen(
            command, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8",
        )
        out: queue.Queue = queue.Queue()
        err: list[str] = []

        def read_out() -> None:
            for line in proc.stdout:
                out.put(line.rstrip("\n"))
            out.put(None)

        def read_err() -> None:
            for line in proc.stderr:
                err.append(line.rstrip("\n"))

        threading.Thread(target=read_out, daemon=True).start()
        threading.Thread(target=read_err, daemon=True).start()
        got: list[str] = []
        quiet, deadline = 0.0, time.time() + 240
        while time.time() < deadline:
            try:
                line = out.get(timeout=0.5)
            except queue.Empty:
                quiet += 0.5
                if quiet >= quiet_s and any(x.startswith(need) for x in got):
                    break
                continue
            quiet = 0.0
            if line is None:
                break
            got.append(line)
        time.sleep(0.3)
        self.learn_keys()
        code = proc.poll()
        result = Result(self, list(args), code, got, list(err))
        result.proc = proc
        return result

    def address(self) -> tuple[str, int] | None:
        entry = self.state().get("board")
        return (entry["host"], entry["port"]) if isinstance(entry, dict) else None

    def get(self, address: str, headers: dict | None = None, method="GET", body=None):
        parts = urlsplit(address)
        conn = http.client.HTTPConnection(parts.hostname, parts.port, timeout=30)
        target = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
        conn.request(method, target, body=body, headers=headers or {})
        answer = conn.getresponse()
        text = answer.read().decode("utf-8", "replace")
        conn.close()
        return answer.status, dict(answer.getheaders()), text

    def stop(self) -> None:
        """The Board's own stop, then the check that it ended."""
        there = self.address()
        if there is None:
            return
        key = self.state().get("key", "")
        at = "127.0.0.1" if there[0] == "0.0.0.0" else there[0]
        base = f"http://{at}:{there[1]}"
        try:
            status, _, text = self.get(
                f"{base}/api/v1/call/board.stop",
                {"X-Chantier-Board-Key": key, "Content-Type": "application/json"}, "POST", "{}",
            )
        except OSError as e:
            status, text = None, f"{type(e).__name__}"
        for _ in range(120):
            if self.address() is None:
                break
            time.sleep(0.5)
        try:
            self.get(f"{base}/")
            silent = False
        except OSError:
            silent = True
        check(f"stop board on port {there[1]}: board.stop {status}, record gone, silent",
              status == 200 and self.address() is None and silent, self.redact(text[:200]))

    def close(self) -> None:
        self.stop()
        rmtree(self.data)


class Result:
    def __init__(self, world, args, code, out, err):
        self.world, self.args, self.code, self.out, self.err = world, args, code, out, err
        self.proc = None

    @property
    def links(self) -> list[str]:
        return [x.removeprefix("progress link: ") for x in self.out if x.startswith("progress link: ")]

    def show(self, label: str) -> None:
        w = self.world
        args = " ".join(w.redact(a) if len(a) < 60 else w.redact(a).replace("C:/demo/s/projects/", "")
                        for a in self.args)
        print(f"--- {label}: chantier {args} (exit {self.code})")
        for line in self.out:
            print("  | " + w.redact(line))
        for line in self.err[:6]:
            print("  ! " + w.redact(line))

    def end(self) -> None:
        """Wait for a board or watcher process this probe started."""
        if self.proc is None:
            return
        if self.proc.poll() is None:
            try:
                self.proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                self.proc.terminate()
                self.proc.wait(timeout=30)

    def kill_own(self) -> None:
        """A watcher this probe started, ended by its own handle."""
        if self.proc is not None and self.proc.poll() is None:
            self.proc.terminate()
            self.proc.wait(timeout=30)


def one_link(label: str, r: Result, project="mobile-app", key=None, port=None) -> str:
    """The line exactly once, instruction right above, address as the running board's."""
    w = r.world
    links = r.links
    declares = [i for i, x in enumerate(r.out) if x == DECLARE]
    at = [i for i, x in enumerate(r.out) if x.startswith("progress link: ")]
    problems = []
    if len(links) != 1 or len(declares) != 1:
        check(label, False, f"link lines {len(links)}, instruction lines {len(declares)}")
        return ""
    if at[0] != declares[0] + 1:
        problems.append("instruction not right above")
    address = links[0]
    parts = urlsplit(address)
    query = parse_qs(parts.query)
    state = w.state()
    read = key or state.get("read_key")
    here = port or (w.address() or (None, None))[1]
    listens = (w.address() or (None, None))[0]
    if parts.netloc != f"{listens}:{here}":
        problems.append(f"address {w.redact(parts.netloc)} is not the board's {listens}:{here}")
    if query.get("k") != [read]:
        problems.append("k is not the read key")
    if state.get("key") and state["key"] in address:
        problems.append("holds the private key")
    if query.get("p") != [project]:
        problems.append(f"p is {query.get('p')}")
    if sorted(query) != ["k", "p"] or parts.fragment != "t3progress":
        problems.append("query or fragment differ")
    if not address.endswith("#t3progress") or " " in address:
        problems.append("the address does not end the line")
    for line in r.out:
        if line.startswith("read-only: "):
            if urlsplit(line.split()[1]).netloc != parts.netloc:
                problems.append("address differs from the read-only line's")
    check(label, not problems, "; ".join(problems) or "once, instruction above, read key, "
          f"p={project}, port of the running board, ends #t3progress")
    return address


def no_link(label: str, r: Result) -> None:
    bad = [x for x in r.out + r.err if "#t3progress" in x or x == DECLARE
           or x.startswith("progress link:")]
    check(label, not bad, f"no line (exit {r.code})" if not bad else f"{len(bad)} link lines")


def shape(r: Result) -> tuple:
    def mask(line: str) -> str:
        line = r.world.redact(line)
        line = re.sub(r"(127\.0\.0\.1|localhost):\d+", r"\1:<port>", line)
        line = re.sub(r"<(private|read) key \d+>", r"<\1 key>", line)
        line = re.sub(r"\d{6}-\d{4}", "<stamp>", line)
        line = re.sub(r"\b(PID|pid) \d+", r"\1 <pid>", line)
        line = re.sub(r"\bport \d+", "port <port>", line)
        line = re.sub(r"cursor \d+|--after \d+", "cursor <n>", line)
        line = re.sub(r"\d{4}-\d\d-\d\dT[\d:]+Z?", "<time>", line)
        return line

    return r.code, [mask(x) for x in r.out], [mask(x) for x in r.err]


def same(label: str, base: Result, head: Result) -> None:
    b, h = shape(base), shape(head)
    detail = ""
    if b != h:
        detail = f"base {b} / head {h}"
    check(f"{label}: head equals base (exit {head.code}, {len(head.out)} lines)", b == h, detail)


# --------------------------------------------------------------------------------- sections


def pair() -> None:
    """C10 and the before and after: open, board started then already running, seat take."""
    for cell, host in CELLS.items():
        print(f"\n===== cell {cell}: env set {host}")
        runs: dict[str, dict[str, Result]] = {}
        for side in ("base", "head"):
            w = World("p", host)
            started = w.start(side, "board", "--host", "127.0.0.1", "--port", str(w.port),
                              "--stop-idle")
            opened = w.cli(side, "open", str(w.ready[0]), "--default-branch", "main")
            joined = w.cli(side, "board")
            seat = w.cli(side, "seat", "take", "session-1")
            run = {"board (started)": started, "open": opened,
                   "board (already running)": joined, "seat take": seat}
            for name, r in run.items():
                r.show(f"{side} {name}")
            if side == "head" and cell.startswith("t3"):
                for name, r in run.items():
                    one_link(f"C3/C10 {cell} {name}", r)
            else:
                for name, r in run.items():
                    no_link(f"C10 {cell} {side} {name}", r)
            w.stop()
            started.end()
            runs[side] = {n: (r, shape(r)) for n, r in run.items()}
            rmtree(w.data)
        for name in runs["base"]:
            (b, bs), (h, hs) = runs["base"][name], runs["head"][name]
            if cell.startswith("t3"):
                stripped = [x for x in hs[1] if x != DECLARE and not x.startswith("progress link:")]
                check(f"{cell} {name}: head less the two lines equals base",
                      stripped == bs[1] and hs[0] == bs[0] and hs[2] == bs[2],
                      "" if stripped == bs[1] else f"base {bs[1]} / head {stripped}")
            else:
                check(f"C10 {cell} {name}: head equals base", bs == hs,
                      "" if bs == hs else f"base {bs} / head {hs}")


def empty() -> None:
    """C3, C4, C6, C8 on a batch opened with no CR (born paused)."""
    w = World("e", T3_VAR)
    started = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    started.show("board started, no batch")
    one_link("C3 board started (no batch)", started)

    def quiet(label, *args):
        r = w.cli("head", *args)
        r.show(label)
        no_link(f"C4 {label}", r)
        return r

    def prints(label, *args):
        r = w.cli("head", *args)
        r.show(label)
        return r, one_link(f"C3 {label}", r)

    quiet("seat take with no batch", "seat", "take", THREAD)
    quiet("seat leave", "seat", "leave", THREAD)
    prints("open with no CR", "open")
    quiet("status", "status")
    quiet("next", "next")
    prints("seat take, batch paused", "seat", "take", THREAD)
    quiet("seat get", "seat", "get")
    f = quiet("foreman set, batch paused", "foreman", "set", "mcp:foreman-thread",
              "--batch", "batch-03", "--epoch", "1")
    check("foreman set ran", f.code == 0, str(f.code))
    prints("foreman transcript, batch paused", "foreman", "transcript", "mcp:foreman-thread",
           "--batch", "batch-03", "--epoch", "1")
    quiet("seat leave", "seat", "leave", THREAD)
    prints("board already running", "board")
    prints("board joined by --seat", "board", "--seat", THREAD)
    prints("web, board running", "web")

    joining = w.start("head", "watch", quiet_s=7.0, need="watch: ")
    joining.show("watch joining the running board")
    no_link("C4 watch joining a running board", joining)
    check("watch joining did not start a board",
          not any("started the board" in x for x in joining.out))
    joining.kill_own()

    print("\n===== C6: the real route")
    r, address = prints("board already running, for C6", "board")
    bare = address.split("#")[0]
    status, headers, _ = w.get(bare, {"Accept": "text/html"})
    cookie = headers.get("Set-Cookie") or headers.get("set-cookie", "")
    location = headers.get("Location") or headers.get("location", "")
    print(f"  GET {w.redact(bare)}\n  -> {status}\n  Location: {w.redact(location)}\n"
          f"  Set-Cookie: {w.redact(cookie)}")
    query = parse_qs(urlsplit(location).query)
    check("C6 303", status == 303)
    check("C6 Location keeps p, no k, no fragment",
          query == {"p": ["mobile-app"]} and "#" not in location)
    value = cookie.split(";")[0].split("=", 1)[1].strip('"')
    check("C6 cookie value is the read key, not the private one",
          value == w.state()["read_key"] and value != w.state()["key"])
    pair_ = cookie.split(";")[0]
    origin = f"http://{urlsplit(address).netloc}"
    s, _, text = w.get(f"{origin}/api/v1/call/board.stop",
                       {"Cookie": pair_, "Origin": origin, "Content-Type": "application/json"},
                       "POST", "{}")
    print(f"  POST /api/v1/call/board.stop with that cookie -> {s}: {w.redact(text[:200])}")
    check("C6 the cookie set is read-only: a write call is refused", s == 403 and "read-only" in text)

    print("\n===== C8: new key and new port")
    old = address
    old_read = w.state()["read_key"]
    r = w.start("head", "board", "--new-key")
    r.show("board --new-key, board running")
    new = one_link("C3/C8 board --new-key, board running", r)
    check("C8 the line holds the new key",
          w.state()["read_key"] != old_read and parse_qs(urlsplit(new).query)["k"] != [old_read])
    s_old, _, _ = w.get(old.split("#")[0], {"Accept": "text/html"})
    s_new, _, _ = w.get(new.split("#")[0], {"Accept": "text/html"})
    print(f"  GET old address -> {s_old}; GET new address -> {s_new}")
    check("C8 the address printed before the new key is refused", s_old == 401 and s_new == 303)
    s_old_cookie, _, _ = w.get(f"{origin}/api/v1/call/board.get",
                               {"X-Chantier-Board-Key": old_read,
                                "Content-Type": "application/json"}, "POST", "{}")
    check("C8 the old read key is refused on the API", s_old_cookie == 401, str(s_old_cookie))

    restarted = w.start("head", "board", "--restart")
    restarted.show("board --restart")
    one_link("C3 board restarted", restarted)
    started.end()
    other = free_port()
    moved = w.start("head", "board", "--restart", "--port", str(other))
    moved.show("board --restart on another port")
    one_link("C3/C8 board on another port holds the new port", moved, port=other)
    restarted.end()
    w.stop()
    moved.end()
    r = w.cli("head", "seat", "take", THREAD)
    r.show("seat take, batch paused, board stopped")
    no_link("C5 board stopped: seat take", r)
    w.close()


def running() -> None:
    """C3 and C9: a batch with eleven CRs; C4 take and the steering's reads; a profile."""
    w = World("r", T3_VAR, extra_crs=10)
    started = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    r = w.cli("head", "open", *map(str, w.ready), "--default-branch", "main")
    r.args = ["open", "<11 ready CRs>", "--default-branch", "main"]
    r.show("open, 11 CRs")
    one_link("C3/C9 open with CRs", r)
    check("C9 the output passes the ten-line cut",
          any(x.startswith("… ") for x in r.out), f"{len(r.out)} lines printed")
    check("C9 both lines whole, watch: not running last",
          DECLARE in r.out and r.links and r.links[0].endswith("#t3progress")
          and r.out[-1].startswith("watch: not running"))
    cr = next((x.split()[0] for x in r.out if x.startswith("CR-")), "CR-101")

    def quiet(label, *args, extra=None):
        out = w.cli("head", *args, extra=extra)
        out.show(label)
        no_link(f"C4 {label}", out)
        return out

    def prints(label, *args):
        out = w.cli("head", *args)
        out.show(label)
        one_link(f"C3 {label}", out)
        return out

    prints("seat take, batch running", "seat", "take", THREAD)
    quiet("status", "status")
    quiet("next", "next")
    quiet("seat get", "seat", "get")
    f = quiet("foreman set", "foreman", "set", "mcp:foreman-thread", "--epoch", "1")
    check("foreman set ran", f.code == 0, str(f.code))
    prints("foreman transcript, batch running", "foreman", "transcript", "mcp:foreman-thread",
           "--epoch", "1")
    taken = quiet("take", "take", cr, "--epoch", "1", "--batch", "batch-03")
    check("take ran", taken.code == 0, str(taken.code))
    quiet("seat leave", "seat", "leave", THREAD)

    print("\n===== profile: web with a profile, and commands run through the server")
    key = w.state()["key"]
    link = f"http://127.0.0.1:{w.port}/?k={key}"
    out = w.cli("head", "login", link, "--project", "mobile-app", project=False)
    out.args = ["login", "<private link>", "--project", "mobile-app"]
    out.show("login")
    check("login stored a profile", out.code == 0)
    quiet("web with a profile", "web")
    for label, args in (
        ("seat take through the server", ["seat", "take", THREAD]),
        ("board status through the server", ["status"]),
    ):
        out = w.cli("head", *args)
        out.show(label)
        no_link(f"C5 {label} (CHANTIER_VIA_SERVER, board inherited T3 variables)", out)
    local = w.cli("head", "--profile", "local", "seat", "take", THREAD)
    local.show("the same seat take run here (--profile local)")
    one_link("control: --profile local prints the line", local)
    w.stop()
    started.end()
    rmtree(w.data)


def server_child() -> None:
    """C5 on the real server route: the Board's own environment holds T3CODE_THREAD_ID, a client
    with no T3 variable runs `open` through it."""
    w = World("v", T3_VAR)
    started = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    link = f"http://127.0.0.1:{w.port}/?k={w.state()['key']}"
    client = {k: "" for k in ("T3CODE_THREAD_ID",)}
    out = w.cli("head", "login", link, "--project", "mobile-app", project=False,
                extra={**client, "CHANTIER_HOST": "claude"})
    out.args = ["login", "<private link>"]
    out.show("login")
    r = w.cli("head", "open", extra={"T3CODE_THREAD_ID": "mcp:client", "CHANTIER_HOST": "t3code"})
    r.show("open through the server")
    no_link("C5 open through the server: no line", r)
    w.stop()
    started.end()
    rmtree(w.data)


def direct() -> None:
    """C3: the Chief of Staff takes the steering (the direct-steering branch)."""
    w = World("t", T3_VAR)
    started = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    w.cli("head", "open", str(w.ready[0]), "--default-branch", "main").show("open")
    w.cli("head", "foreman", "set", THREAD, "--epoch", "1").show("foreman set")
    r = w.cli("head", "foreman", "transcript", THREAD, "--epoch", "1")
    r.show("foreman transcript of the chief")
    check("the direct-steering branch ran", any(x.startswith("steering direct") for x in r.out))
    one_link("C3 foreman transcript, direct steering, batch running", r)
    w.stop()
    started.end()
    rmtree(w.data)


def startboard() -> None:
    """C3: --new-key with no board, web and watch that start the board."""
    w = World("s", T3_VAR)
    r = w.start("head", "board", "--new-key")
    r.show("board --new-key, no board running")
    one_link("C3 board --new-key, no board running", r)
    w.stop()
    r.end()

    r = w.cli("head", "web")
    r.show("web starts the board")
    one_link("C3 web, board started by it", r)
    again = w.cli("head", "web")
    again.show("web, already running")
    one_link("C3 web, already running", again)
    w.stop()

    opened = w.cli("head", "open", str(w.ready[0]), "--default-branch", "main")
    opened.show("open with no board")
    no_link("C5 open with no board", opened)
    seat = w.cli("head", "seat", "take", THREAD)
    seat.show("seat take with no board")
    no_link("C5 seat take with no board", seat)
    watch = w.start("head", "watch", quiet_s=7.0, need="watch: ")
    watch.show("watch that starts the board")
    check("this watch started the board", any("started the board" in x for x in watch.out))
    one_link("C3 watch that starts the board", watch)
    second = w.start("head", "watch", "--once")
    second.show("watch --once")
    no_link("C4 watch --once", second)
    second.end()
    watch.kill_own()
    w.stop()
    rmtree(w.data)


def silent() -> None:
    """C5: the cells that owe no line, each run at base and at head and compared."""
    print("\n===== C5 no board")
    runs = {}
    for side in ("base", "head"):
        w = World("n", T3_VAR)
        out = [w.cli(side, "open", str(w.ready[0]), "--default-branch", "main"),
               w.cli(side, "seat", "take", THREAD),
               w.cli(side, "foreman", "set", "mcp:foreman-thread", "--epoch", "1"),
               w.cli(side, "foreman", "transcript", "mcp:foreman-thread", "--epoch", "1")]
        runs[side] = [(r, shape(r)) for r in out]
        rmtree(w.data)
    compare("no board", runs)

    print("\n===== C5 dead board (a record whose process has ended)")
    runs = {}
    for side in ("base", "head"):
        w = World("d", T3_VAR)
        board = w.start(side, "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
        record = w.state()["board"]
        w.stop()
        board.end()
        state = w.state()
        state["board"] = record
        w.state_path().write_text(json.dumps(state), encoding="utf-8")
        check(f"{side}: the record names an ended process",
              board.proc.poll() is not None and "board" in w.state())
        out = [w.cli(side, "open", str(w.ready[0]), "--default-branch", "main"),
               w.cli(side, "seat", "take", THREAD),
               w.cli(side, "foreman", "set", "mcp:foreman-thread", "--epoch", "1"),
               w.cli(side, "foreman", "transcript", "mcp:foreman-thread", "--epoch", "1")]
        runs[side] = [(r, shape(r)) for r in out]
        rmtree(w.data)
    compare("dead board", runs)

    print("\n===== C5 no read key (read_key removed from board.json while the board runs)")
    runs = {}
    for side in ("base", "head"):
        w = World("k", T3_VAR)
        board = w.start(side, "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")

        def drop():
            state = w.state()
            state.pop("read_key", None)
            w.state_path().write_text(json.dumps(state), encoding="utf-8")

        out = []
        for args in (["open", str(w.ready[0]), "--default-branch", "main"],
                     ["seat", "take", THREAD],
                     ["foreman", "set", "mcp:foreman-thread", "--epoch", "1"],
                     ["foreman", "transcript", "mcp:foreman-thread", "--epoch", "1"],
                     ["web"]):
            drop()
            out.append(w.cli(side, *args))
            check(f"{side} {args[0]}: still no read key after it", "read_key" not in w.state())
        runs[side] = [(r, shape(r)) for r in out]
        w.stop()
        board.end()
        rmtree(w.data)
    compare("no read key", runs)

    print("\n===== C5 no project chosen (surface root, no --project)")
    runs = {}
    for side in ("base", "head"):
        w = World("c", T3_VAR)
        board = w.start(side, "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle",
                        project=False)
        joined = w.cli(side, "board", project=False)
        web = w.cli(side, "web", project=False)
        w.stop()
        board.end()
        started = w.cli(side, "web", project=False)
        out = [board, joined, web, started]
        runs[side] = [(r, shape(r)) for r in out]
        w.stop()
        rmtree(w.data)
    compare("no project", runs)

    print("\n===== C5 CHANTIER_VIA_SERVER set")
    runs = {}
    via = {"CHANTIER_VIA_SERVER": "1"}
    for side in ("base", "head"):
        w = World("x", T3_VAR)
        board = w.start(side, "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle",
                        extra=via)
        out = [board]
        for args in (["board"], ["open", str(w.ready[0]), "--default-branch", "main"],
                     ["seat", "take", THREAD], ["foreman", "set", "mcp:foreman-thread", "--epoch", "1"],
                     ["foreman", "transcript", "mcp:foreman-thread", "--epoch", "1"], ["web"]):
            out.append(w.cli(side, *args, extra=via))
        w.stop()
        board.end()
        watch = w.start(side, "watch", quiet_s=7.0, need="watch: ", extra=via)
        out.append(watch)
        runs[side] = [(r, shape(r)) for r in out]
        watch.kill_own()
        w.stop()
        rmtree(w.data)
    compare("via server", runs)


def compare(cell: str, runs: dict) -> None:
    for (base, bs), (head, hs) in zip(runs["base"], runs["head"], strict=True):
        head.show(f"head, {cell}")
        no_link(f"C5 {cell}: {head.args[0]}", head)
        detail = "" if bs == hs else f"base {bs} / head {hs}"
        check(f"C5 {cell}: {head.args[0]} head equals base (exit {hs[0]})", bs == hs, detail)


def odd_project() -> None:
    """C1 on the real CLI: a project id with spaces and an `&`."""
    name = "R&D app"
    w = World("o", T3_VAR, project=name)
    board = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    board.show("board, project `R&D app`")
    address = one_link("C1 project id with a space and & comes back whole", board, project=name)
    bare = address.split("#")[0]
    status, headers, _ = w.get(bare, {"Accept": "text/html"})
    location = headers.get("Location") or headers.get("location", "")
    print(f"  GET -> {status}, Location: {w.redact(location)}")
    check("C6 303 keeps an encoded p",
          status == 303 and parse_qs(urlsplit(location).query) == {"p": [name]})
    w.stop()
    board.end()
    rmtree(w.data)


def network() -> None:
    """C2 on a Board that listens on the network: the line's address and port are those of the
    `read-only:` line, not those of the loopback form."""
    w = World("l", T3_VAR)
    started = w.start("head", "board", "--host", "0.0.0.0", "--port", str(w.port), "--stop-idle")
    runs = [("board started", started),
            ("board already running", w.cli("head", "board")),
            ("open", w.cli("head", "open", str(w.ready[0]), "--default-branch", "main")),
            ("seat take", w.cli("head", "seat", "take", THREAD))]
    public = next(x.split()[1] for x in started.out if x.startswith("read-only: "))
    local = next(x.split()[4] for x in started.out if x.startswith("on this machine, read-only: "))
    host = urlsplit(public).hostname
    check("the board listens on the network", w.address()[0] == "0.0.0.0" and host != "127.0.0.1")
    for name, r in runs:
        r.show(name)
        one = len(r.links) == 1
        same_at = one and urlsplit(r.links[0]).netloc == urlsplit(public).netloc
        differs = one and urlsplit(r.links[0]).netloc != urlsplit(local).netloc
        check(f"C2 network {name}: once, address and port of the read-only line, not loopback's",
              same_at and differs and r.links[0].startswith(public + "&p=mobile-app"))
    w.stop()
    started.end()
    rmtree(w.data)


def main() -> None:
    for side, root in ROOTS.items():
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root / "skills" / "chantier" / "scripts" / "cli" / "src")
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        where = subprocess.run([str(PY), "-c", "import chantier;print(chantier.__file__)"],
                               capture_output=True, text=True, env=env, cwd=DATA).stdout.strip()
        sha = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True,
                             text=True).stdout.strip()
        ok = Path(where).resolve().is_relative_to(root)
        print(f"{side}: {sha}; imports its own tree: {ok}")
    for name in sys.argv[4:]:
        print(f"\n########## {name}")
        globals()[name]()
        sys.stdout.flush()
    print(f"\nFAILED CHECKS: {len(failures)}")
    for f in failures:
        print(f"  - {f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    DATA.mkdir(parents=True, exist_ok=True)
    main()
