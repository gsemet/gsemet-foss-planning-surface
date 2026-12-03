"""CR-566 findings 8 and 7 followed to a running watcher, by the commands the CLI prints.

Each scratch repository holds a plugin manifest named `chantier`, so the CLI is in the dev mode:
every line it prints, and the board its watcher starts, run the worktree's code
(`uv run --no-sync --project <wt>`), never a `uvx` build.

Usage: python live-probe.py <worktree> <scratch folder> [8] [7a] [7b]
"""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

WT = Path(sys.argv[1]).resolve()
S = Path(sys.argv[2]).resolve()
RUN = S / "r"
UUID = "5f0c2d4e-1111-2222-3333-444455556666"
HEX = "0123456789abcdef0123456789abcdef"
VARS = {"claude": "CLAUDE_CODE_SESSION_ID", "t3code": "T3CODE_THREAD_ID"}
HOME = Path.home()
CLI = ["uv", "run", "--no-sync", "--project", str(WT), "chantier"]
STARTED: list[subprocess.Popen] = []  # every process this probe starts itself


def clean(text: str) -> str:
    for path, name in ((WT, "<wt>"), (RUN, "<run>"), (S, "<scratch>"), (HOME, "~")):
        for form in (path.as_posix(), str(path), str(path).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), lambda _: name, text, flags=re.I)
    return text


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def env(host: str, sid: str, *, name_host: bool = True) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items()
         if not k.upper().startswith(("CHANTIER", "T3CODE", "CLAUDE", "COPILOT"))
         and k.upper() not in ("AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")}
    e["CHANTIER_CONFIG_HOME"] = str(RUN / "cfg")
    e["HOME"] = e["USERPROFILE"] = str(RUN / "home")
    e["PYTHONDONTWRITEBYTECODE"] = e["PYTHONUNBUFFERED"] = "1"
    e["PYTHONIOENCODING"] = "utf-8"
    if name_host:
        e["CHANTIER_HOST"] = host
    e[VARS[host]] = sid
    return e


def who(e: dict[str, str]) -> str:
    return " ".join(f"{k}={v}" for k, v in sorted(e.items())
                    if k in ("CHANTIER_HOST", *VARS.values()))


def run(repo: Path, e: dict[str, str], argv: list[str], label: str = "", tail: int = 1,
        quiet: bool = False) -> tuple[int, list[str], str]:
    p = subprocess.run(argv, cwd=repo, env=e, capture_output=True, text=True,
                       encoding="utf-8", timeout=120)
    out = p.stdout.splitlines()
    if not quiet:
        shown = ["chantier", *argv[len(CLI):]] if argv[:len(CLI)] == CLI else argv
        say(f"$ [{who(e)}] {' '.join(shown)}  {label}")
        say(f"  exit {p.returncode}")
        for line in (out[-tail:] if tail else out):
            say(f"  | {line}")
        if p.stderr.strip():
            say("  stderr: " + p.stderr.strip()[-500:])
    return p.returncode, out, p.stderr


def cli(repo: Path, e: dict[str, str], *args: str, **kw) -> tuple[int, list[str], str]:
    return run(repo, e, [*CLI, *args], **kw)


def new_repo(name: str) -> Path:
    r = RUN / name
    (r / ".claude-plugin").mkdir(parents=True)
    (r / ".claude-plugin" / "plugin.json").write_text('{"name": "chantier"}\n', encoding="utf-8")
    (r / "README.md").write_text("demo\n")
    (r / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
    for args in (["init", "--quiet", "-b", "main"], ["add", "."],
                 ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "i"],
                 ["remote", "add", "origin", "git@gitlab.example.com:acme/demo.git"]):
        subprocess.run(["git", *args], cwd=r, check=True, capture_output=True)
    return r


def prepare(repo: Path, e: dict[str, str]) -> Path:
    code, out, err = cli(repo, e, "file", "Alpha", quiet=True)
    assert code == 0, err
    folder = repo / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text("# Alpha\n\nDo it.\n", encoding="utf-8")
    return folder


def record(repo: Path) -> dict:
    return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))


def server_data(repo: Path) -> dict:
    p = repo / ".git/chantier/server.json"
    try:
        return json.loads(p.read_text("utf-8"))
    except (OSError, ValueError):
        return {}


def printed(line: str, pattern: str) -> list[str]:
    """The command a printed line holds, as argv, unchanged."""
    m = re.search(pattern, line)
    assert m, f"no command for {pattern!r} in {line!r}"
    return shlex.split(m[1])


WATCH_CHIEF = r"start in the background: (.+?); after the user's no"
WATCH_FOREMAN = r"for the Foreman, start in the background: (.+)$"


class Bg:
    def __init__(self, repo: Path, e: dict[str, str], argv: list[str], name: str) -> None:
        self.log = S / f"{name}.out"
        with self.log.open("w", encoding="utf-8") as f:
            self.p = subprocess.Popen(argv, cwd=repo, env=e, stdout=f, stderr=subprocess.STDOUT)
        STARTED.append(self.p)
        say(f"$ [{who(e)}] {' '.join(argv)}   (background, mine, PID {self.p.pid})")

    def show(self) -> None:
        for line in self.log.read_text("utf-8").splitlines():
            say(f"  | {line}")

    def wait(self, seconds: float) -> bool:
        """True when it ended within `seconds`."""
        try:
            self.p.wait(timeout=seconds)
            return True
        except subprocess.TimeoutExpired:
            return False

    def stop(self) -> None:
        if self.p.poll() is None:
            subprocess.run(["taskkill", "/PID", str(self.p.pid), "/T", "/F"], capture_output=True)
            self.p.wait(timeout=30)


def until(check, seconds: float) -> bool:
    deadline = time.time() + seconds
    while time.time() < deadline:
        if check():
            return True
        time.sleep(1)
    return bool(check())


def board_entry(repo: Path) -> dict | None:
    return server_data(repo).get("server")


def process_line(pid: int) -> str:
    p = subprocess.run(
        ["powershell", "-NoProfile", "-Command",
         f"(Get-CimInstance Win32_Process -Filter 'ProcessId={int(pid)}').CommandLine"],
        capture_output=True, text=True, errors="replace", timeout=60)
    return p.stdout.strip()


def describe_board(repo: Path, seen: dict) -> None:
    data = server_data(repo)
    entry = data.get("server") or {}
    seen.update(entry)
    seen["key"] = data.get("key") or entry.get("key")
    say(f"  board the watcher started: PID {entry.get('pid')}, host {entry.get('host')}, "
        f"port {entry.get('port')}, source {entry.get('source')!r}")
    say(f"  its command line: {process_line(entry['pid'])}")


def end_board(repo: Path, seen: dict) -> None:
    if not seen:
        return
    gone = until(lambda: board_entry(repo) is None, 60)
    if gone:
        say("  the board stopped by itself (its seat left): no `server` entry in server.json")
    else:
        req = urllib.request.Request(
            f"http://127.0.0.1:{seen['port']}/api/v1/call/server.stop", data=b"{}",
            headers={"X-Chantier-Board-Key": str(seen["key"]), "Content-Type": "application/json"},
            method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                say(f"  POST server.stop (key <key>) -> {resp.status}")
        except Exception as ex:  # reported, not hidden
            say(f"  POST server.stop failed: {ex!r}")
        say(f"  server entry gone: {until(lambda: board_entry(repo) is None, 60)}")
    dead = until(lambda: not process_line(seen["pid"]), 60)
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{seen['port']}/", timeout=5)
        answers = True
    except Exception:
        answers = False
    say(f"  board PID {seen['pid']} gone: {dead}; port {seen['port']} still answers: {answers}")


def lock_of(repo: Path, key: str) -> list[Path]:
    return list((repo / ".git/chantier").glob(f"watch-*/{key}.lock"))


def finding_8() -> None:
    say("\n=== finding 8: `open` with no seat, then the printed commands, verbatim")
    r = new_repo("f8")
    me = env("claude", "s-me")
    folder = prepare(r, me)
    say(f"  seat.json before open: {(r / '.agents/changes/seat.json').is_file()}")
    code, out, err = cli(r, me, "open", str(folder), "--default-branch", "main", tail=0)
    assert code == 0, err
    last = out[-1]
    say(f"  last line says `take the seat first`: "
        f"{last.startswith('watch: not running: for the Chief of Staff, take the seat first (')}")
    say(f"  index of `seat take` = {last.find(' seat take <session id>)')}, "
        f"index of `watch --after` = {last.find(' watch --after ')}")
    take = printed(last, r"take the seat first \((.+?)\), then")
    watch = printed(last, WATCH_CHIEF)
    seen: dict = {}
    bg = None
    try:
        say("\n  control: the watch command before the take")
        run(r, me, watch, label="(before the take)", tail=0)
        say(f"  server.json has a server entry: {board_entry(r) is not None}")
        say("\n  the take the line names (placeholder filled), then the same watch command")
        run(r, me, [a if a != "<session id>" else "s-me" for a in _joined(take)], tail=0)
        say(f"  server entry before the watcher: {board_entry(r) is not None}")
        bg = Bg(r, me, watch, "f8-watch")
        up = until(lambda: bool(lock_of(r, "s-me")) and board_entry(r) is not None
                   and "board:" in bg.log.read_text("utf-8"), 90)
        say(f"  watcher linked to a board it started: {up}")
        if board_entry(r):
            describe_board(r, seen)
        ended = bg.wait(25)
        say(f"  25 s later (two seat checks): ended = {ended}; lock files = "
            f"{[p.relative_to(r).as_posix() for p in lock_of(r, 's-me')]}")
        bg.show()
        say(f"  output holds `no seat`: {'no seat' in bg.log.read_text('utf-8')}")
        say("\n  row `the session holds a watcher lock`:")
        batch = record(r)["id"]
        for c in (("status", "--batch", batch), ("next",), ("seat", "get")):
            code, out, err = cli(r, me, *c, quiet=True)
            n = [x for x in out if x.startswith("watch: not running")]
            say(f"$ chantier {' '.join(c)} -> exit {code}, `watch: not running` lines: {len(n)}")
        say("\n  end: another session takes the seat")
        cli(r, env("claude", "s-else"), "seat", "take", "s-else", "--over", "s-me", tail=2)
        say(f"  watcher ended by itself: {bg.wait(100)} (exit {bg.p.returncode})")
        bg.show()
    finally:
        if bg:
            bg.stop()
        end_board(r, seen)


def _joined(take: list[str]) -> list[str]:
    """shlex splits `<session id>` in two: join it back."""
    return [*take[:-2], f"{take[-2]} {take[-1]}"]


def finding_7(name: str, own: str, given: str, name_host: bool) -> None:
    say(f"\n=== finding 7 ({name}): Foreman own id `{own}`, claim typed `{given}`, "
        f"CHANTIER_HOST {'set' if name_host else 'NOT set'}")
    r = new_repo(name)
    chief_id = "mcp:00000000-aaaa-bbbb-cccc-000000000001"
    chief_key = re.sub(r"[^A-Za-z0-9-]", "", chief_id)
    chief = env("t3code", chief_id, name_host=name_host)
    fore = env("t3code", own, name_host=name_host)
    fore_key = re.sub(r"[^A-Za-z0-9-]", "", own)
    folder = prepare(r, chief)
    code, out, err = cli(r, chief, "open", str(folder), "--default-branch", "main", tail=1)
    assert code == 0, err
    batch = record(r)["id"]
    cli(r, chief, "foreman", "set", "mcp:foreman-session", "--epoch", "1", quiet=True)
    code, out, err = cli(r, chief, "seat", "take", chief_id, tail=0)
    # `seat take` may print a note of another session's inbox write after the watch line
    chief_watch = printed(next(x for x in out if x.startswith("watch: not running")), WATCH_CHIEF)
    seen: dict = {}
    cw = fw = None
    try:
        say("\n  the Chief of Staff's watcher, by its printed command")
        cw = Bg(r, chief, chief_watch, f"{name}-chief")
        say(f"  linked: {until(lambda: board_entry(r) is not None and 'board:' in cw.log.read_text('utf-8'), 90)}")
        describe_board(r, seen)
        cw.show()

        say("\n  before the claim, the Foreman's session (seat is the Chief of Staff's)")
        code, out, err = cli(r, fore, "status", "--batch", batch, quiet=True)
        say(f"  status exit {code}, `watch: not running` lines: "
            f"{sum(x.startswith('watch: not running') for x in out)}")
        n = chief_watch[chief_watch.index("--after") + 1]
        say("  control, finding 7's symptom: the same watch command run with no claim")
        run(r, fore, chief_watch, label="(unclaimed)", tail=2)

        say("\n  the claim, typed with the bare id")
        cli(r, fore, "foreman", "transcript", given, "--epoch", "1", "--batch", batch, tail=0)
        d = record(r)
        say(f"  record: foreman_transcript={d['foreman_transcript']!r} "
            f"foreman_transcripts={d['foreman_transcripts']} "
            f"claims={[c['transcript'] for c in d['foreman_claims']]} steering={d['steering']}")
        cli(r, fore, "foreman", "transcript", given, "--epoch", "1", "--batch", batch,
            label="(repeat, bare id)", tail=0)
        cli(r, fore, "foreman", "transcript", "s-unrelated", "--epoch", "1", "--batch", batch,
            label="(another id: still refused)", tail=0)
        code, out, err = cli(r, fore, "status", "--batch", batch, label="(last line)")
        line = out[-1]
        say(f"  is the Foreman's line: {line.startswith('watch: not running: for the Foreman, ')}")
        command = printed(line, WATCH_FOREMAN)

        say("\n  the Foreman's watcher, by its printed command")
        fw = Bg(r, fore, command, f"{name}-foreman")
        say(f"  lock held: {until(lambda: bool(lock_of(r, fore_key)), 60)}")
        ended = fw.wait(35)
        say(f"  35 s later (three seat checks): ended = {ended}")
        fw.show()
        say(f"  output holds `another session's`: "
            f"{'another session' in fw.log.read_text('utf-8')}")
        code, out, err = cli(r, chief, "status", "--batch", batch, quiet=True)
        for x in out:
            if x.startswith(("foreman watch:", "watch:")):
                say(f"  Chief of Staff's status | {x}")
        code, out, err = cli(r, fore, "status", "--batch", batch, quiet=True)
        say(f"  Foreman's status while it runs, `watch: not running` lines: "
            f"{sum(x.startswith('watch: not running') for x in out)}")

        say("\n  end: another thread takes the seat (ends the Chief of Staff's watcher)")
        cli(r, env("t3code", "mcp:else", name_host=name_host), "seat", "take", "mcp:else",
            "--over", chief_id, tail=2)
        say(f"  Chief of Staff's watcher ended: {cw.wait(100)} (exit {cw.p.returncode})")
        cw.show()
        say(f"  Foreman's watcher 12 s after the seat moved: ended = {fw.wait(12)}")
        say(f"  chief lock key {chief_key}; foreman lock key {fore_key}")
    finally:
        if cw:
            cw.stop()
        end_board(r, seen)
        if fw:
            gone = fw.wait(90)
            say(f"  Foreman's watcher ended once the board was gone: {gone}")
            fw.show()
            fw.stop()
            say(f"  Foreman's watcher process gone: {fw.p.poll() is not None}")


def main() -> None:
    (RUN / "cfg").mkdir(parents=True)
    (RUN / "home").mkdir()
    only = sys.argv[3:] or ["8", "7a", "7b"]
    try:
        if "8" in only:
            finding_8()
        if "7a" in only:
            finding_7("f7a", f"mcp:{UUID}", UUID, True)
        if "7b" in only:
            finding_7("f7b", f"mcp:launch:{HEX}", HEX, False)
    finally:
        left = [p.pid for p in STARTED if p.poll() is None]
        say(f"\nbackground processes of this probe still running: {left}")


main()
