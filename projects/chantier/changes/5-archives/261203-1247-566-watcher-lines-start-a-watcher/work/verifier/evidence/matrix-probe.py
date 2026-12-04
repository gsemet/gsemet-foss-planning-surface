"""Matrix probe of CR-566: every cell through the real CLI of the worktree, on throwaway repos.

Usage: python probe.py <worktree> <this scratch folder>
"""

from __future__ import annotations

import json
import os
import shutil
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
VARS = {"claude": "CLAUDE_CODE_SESSION_ID", "copilot": "COPILOT_AGENT_SESSION_ID",
        "t3code": "T3CODE_THREAD_ID"}
HOME = Path.home()


def clean(text: str) -> str:
    for path, name in ((WT, "<wt>"), (RUN, "<run>"), (S, "<scratch>"), (HOME, "~")):
        for form in (path.as_posix(), str(path), str(path).replace("\\", "\\\\")):
            text = text.replace(form, name)
    return text


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def env(host: str | None, sid: str | None, **extra: str) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items()
         if not k.upper().startswith(("CHANTIER", "T3CODE", "CLAUDE", "COPILOT"))
         and k.upper() not in ("AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")}
    e["CHANTIER_CONFIG_HOME"] = str(RUN / "cfg")
    e["HOME"] = e["USERPROFILE"] = str(RUN / "home")
    e["PYTHONDONTWRITEBYTECODE"] = "1"
    e["PYTHONIOENCODING"] = "utf-8"
    if host:
        e["CHANTIER_HOST"] = host
        if sid is not None:
            e[VARS[host]] = sid
    e.update(extra)
    return e


CLI = ["uv", "run", "--no-sync", "--project", str(WT), "chantier"]


def cli(repo: Path, e: dict[str, str], *args: str, label: str = "", tail: int = 1,
        quiet: bool = False) -> tuple[int, list[str], str]:
    p = subprocess.run([*CLI, *args], cwd=repo, env=e, capture_output=True, text=True,
                       encoding="utf-8", timeout=120)
    out = p.stdout.splitlines()
    if not quiet:
        who = " ".join(f"{k}={v}" for k, v in sorted(e.items())
                       if k in ("CHANTIER_HOST", "CHANTIER_VIA_SERVER", *VARS.values()))
        say(f"$ [{who or 'no host, no session id'}] chantier {' '.join(args)}  {label}")
        say(f"  exit {p.returncode}")
        for line in (out[-tail:] if tail else out):
            say(f"  | {line}")
        if p.stderr.strip():
            say("  stderr: " + p.stderr.strip()[-600:])
    return p.returncode, out, p.stderr


def git(*args: str, cwd: Path) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


def new_repo(name: str) -> Path:
    r = RUN / name
    r.mkdir(parents=True)
    git("init", "--quiet", "-b", "main", cwd=r)
    (r / "README.md").write_text("demo\n")
    (r / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
    git("add", ".", cwd=r)
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init", cwd=r)
    git("remote", "add", "origin", "git@gitlab.example.com:acme/demo.git", cwd=r)
    return r


def prepare(repo: Path, e: dict[str, str]) -> Path:
    code, out, err = cli(repo, e, "file", "Alpha", quiet=True)
    assert code == 0, err
    folder = repo / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text("# Alpha\n\nDo it.\n", encoding="utf-8")
    return folder


def record(repo: Path) -> dict:
    return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))


def seat_json(repo: Path) -> Path:
    return repo / ".agents/changes/seat.json"


def opened(name: str, host: str, chief: str | None = "chief-1", seat: bool = True) -> Path:
    """A batch opened by a Chief of Staff of `host`, a Foreman session set, no transcript yet."""
    r = new_repo(name)
    e = env(host, chief)
    folder = prepare(r, e)
    code, _, err = cli(r, e, "open", str(folder), "--default-branch", "main", quiet=True)
    assert code == 0, err
    if seat:
        code, _, err = cli(r, e, "seat", "take", "s-chief", quiet=True)
        assert code == 0, err
    code, _, err = cli(r, e, "foreman", "set", "s-foreman", "--epoch", "1", quiet=True)
    assert code == 0, err
    return r


def foreman_cell(title: str, name: str, host: str | None, own: str | None, given: str,
                 chief_host: str = "", repeat: bool = True) -> None:
    say(f"\n=== {title}")
    r = opened(name, chief_host or host or "claude")
    fm = env(host, own)
    batch = record(r)["id"]
    cli(r, fm, "foreman", "transcript", given, "--epoch", "1", "--batch", batch, tail=0)
    d = record(r)
    say(f"  record: foreman_transcript={d['foreman_transcript']!r} "
        f"foreman_transcripts={d['foreman_transcripts']} "
        f"claims={[c['transcript'] for c in d['foreman_claims']]}")
    if repeat:
        cli(r, fm, "foreman", "transcript", given, "--epoch", "1", "--batch", batch,
            label="(repeat)", tail=0)
        d = record(r)
        say(f"  record: foreman_transcript={d['foreman_transcript']!r} "
            f"foreman_transcripts={d['foreman_transcripts']}")
    cli(r, fm, "status", "--batch", batch, label="(last line)")
    # a real watcher of that session: no board runs here, so it must end at once
    cli(r, fm, "watch", "--after", "0", label="(real watcher, no board running)", tail=0)
    say(f"  server.json exists after it: {(r / '.git/chantier/server.json').is_file()}")


def watch_lines_of(out: list[str]) -> list[str]:
    return [x for x in out if x.startswith("watch: not running")]


def seat_row(title: str, repo: Path, e: dict[str, str], commands=(("status",), ("next",))) -> None:
    say(f"\n--- row: {title}")
    p = seat_json(repo)
    say("  seat.json: " + (repr(p.read_text("utf-8")[:160]) if p.is_file() else "absent"))
    for c in commands:
        code, out, err = cli(repo, e, *c, quiet=True)
        found = watch_lines_of(out)
        say(f"$ chantier {' '.join(c)} -> exit {code}, `watch: not running` lines: {len(found)}"
            + (f", last output line is it: {out[-1] == found[-1]}" if found else ""))
        for line in found:
            say(f"  | {line}")
        if code:
            say("  stderr: " + err.strip()[-600:])
            say("  stdout tail: " + " / ".join(out[-3:]))


def cells_7() -> None:
    say("\n=== cell 7: the area 2 table")
    r = opened("c7", "claude", seat=False)
    me = env("claude", "s-me")
    batch = record(r)["id"]
    cmds = (("status", "--batch", batch), ("next",))

    seat_row("no seat recorded", r, me, cmds)

    cli(r, env("claude", None), "seat", "take", "s-nosid", label="(a host with no session id)",
        tail=0)
    seat_row("seat with no transcript", r, me, cmds)

    cli(r, me, "seat", "take", "s-me", "--over", "s-nosid", tail=0)
    seat_row("seat held by this session", r, me, cmds)
    cli(r, me, "seat", "get", tail=0)

    cli(r, env("claude", "s-other"), "seat", "take", "s-other", "--over", "s-me", tail=0)
    seat_row("seat is another session's", r, me, cmds)
    cli(r, me, "seat", "get", tail=0)

    seat_row("no session key (host given, no session id), seat another's", r,
             env("claude", None), cmds)
    seat_row("no session key (no host at all), seat another's", r, env(None, None), cmds)

    seat_row("server client (CHANTIER_VIA_SERVER), no seat rule applies", r,
             env("claude", "s-me", CHANTIER_VIA_SERVER="1"), cmds)
    seat_json(r).unlink()
    seat_row("server client (CHANTIER_VIA_SERVER), no seat", r,
             env("claude", "s-me", CHANTIER_VIA_SERVER="1"), cmds)

    bad = {
        "bad JSON": b"{not json",
        "wrong type: session a list": b'{"session": ["x"]}',
        "wrong type: transcript a number": b'{"session": "s", "transcript": 5}',
        "wrong type: top level a list": b"[1, 2]",
        "not UTF-8": b"\xff\xfe\x00garbage",
        "empty file": b"",
    }
    for title, raw in bad.items():
        seat_json(r).write_bytes(raw)
        say(f"\n--- row: seat.json cannot be read ({title}); bytes {raw!r}")
        for c in cmds:
            code, out, err = cli(r, me, *c, quiet=True)
            found = watch_lines_of(out)
            say(f"$ chantier {' '.join(c)} -> exit {code}, `watch: not running` lines: "
                f"{len(found)}, holds `seat take`: {any('seat take' in x for x in found)}")
            for line in found:
                say(f"  | {line}")
            if code:
                say("  stderr: " + err.strip()[-400:])

    say("\n--- row: it is the Foreman, the seat another's / absent / unreadable")
    f = opened("c7f", "claude")
    fm = env("claude", "s-fore")
    fb = record(f)["id"]
    cli(f, fm, "foreman", "transcript", "s-fore", "--epoch", "1", "--batch", fb, tail=0)
    seat_row("Foreman, seat another's", f, fm, (("status", "--batch", fb),))
    seat_json(f).write_bytes(b"{not json")
    seat_row("Foreman, seat.json bad JSON", f, fm, (("status", "--batch", fb),))
    seat_json(f).unlink()
    seat_row("Foreman, no seat", f, fm, (("status", "--batch", fb),))


def open_with_bad_seat() -> None:
    say("\n--- `open` itself prints the line over an unreadable seat.json")
    r = new_repo("c7o")
    e = env("claude", "s-me")
    folder = prepare(r, e)
    seat_json(r).write_bytes(b"{not json")
    cli(r, e, "open", str(folder), "--default-branch", "main", label="(last line)")


def server_entry(repo: Path) -> dict | None:
    p = repo / ".git/chantier/server.json"
    if not p.is_file():
        return None
    return json.loads(p.read_text("utf-8"))


def tree_kill(proc: subprocess.Popen) -> None:
    if proc.poll() is None:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)


def cell_8() -> None:
    say("\n=== cell 8: finding 8 end to end; then a real watcher holds its lock (cell 7 row)")
    r = new_repo("c8")
    me = env("claude", "s-me")
    folder = prepare(r, me)
    say(f"  seat.json before open: {'present' if seat_json(r).is_file() else 'absent'}")
    code, out, err = cli(r, me, "open", str(folder), "--default-branch", "main",
                         label="(whole output)", tail=0)
    last = out[-1]
    say(f"  last line starts `take the seat first`: "
        f"{last.startswith('watch: not running: for the Chief of Staff, take the seat first (')}")
    say(f"  index of ` seat take <session id>)` = {last.find(' seat take <session id>)')}, "
        f"index of ` watch --after ` = {last.find(' watch --after ')}")
    after = last.split(" watch --after ")[1].split()[0]
    cli(r, me, "watch", "--after", after, "--stream",
        label="(the watch command BEFORE the take, real watcher)", tail=0)
    code, out, err = cli(r, me, "seat", "take", "s-me", label="(as the line says)", tail=0)

    batch = record(r)["id"]
    board_log = (S / "board.out").open("w", encoding="utf-8")
    board = subprocess.Popen([*CLI, "serve", "--port", "0", "--stop-idle", "--ui", "none"],
                             cwd=r, env=me, stdout=board_log, stderr=subprocess.STDOUT)
    watcher = None
    stopped = False
    try:
        deadline = time.time() + 90
        entry = None
        while time.time() < deadline:
            data = server_entry(r)
            entry = (data or {}).get("server")
            if entry and entry.get("port"):
                break
            time.sleep(1)
        assert entry, "the scratch board did not start"
        say(f"  scratch board (mine, --port 0 --stop-idle) up: PID {entry['pid']}, "
            f"host {entry['host']}, port {entry['port']}")
        wlog = S / "watch.out"
        with wlog.open("w", encoding="utf-8") as wf:
            watcher = subprocess.Popen([*CLI, "watch", "--after", after, "--stream"], cwd=r,
                                       env=me, stdout=wf, stderr=subprocess.STDOUT)
            locks = r / ".git/chantier"
            held = None
            deadline = time.time() + 60
            while time.time() < deadline and watcher.poll() is None:
                held = list(locks.glob("watch-*/s-me.lock"))
                if held and wlog.read_text("utf-8").strip():
                    break
                time.sleep(1)
            time.sleep(5)
            say(f"  watcher after the take: still running = {watcher.poll() is None}; "
                f"lock file = {[p.relative_to(r).as_posix() for p in held or []]}")
            say("  watcher output so far:")
            for line in wlog.read_text("utf-8").splitlines():
                say(f"  | {line}")
            seat_row("this session holds a watcher lock (real watcher running)", r, me,
                     (("status", "--batch", batch), ("next",), ("seat", "get")))
            other_sid = env("claude", "s-else")
            say("\n  same repository, another session, while that lock is held:")
            seat_row("another session while s-me's watcher runs, seat s-me's", r, other_sid,
                     (("status", "--batch", batch),))
            cli(r, other_sid, "seat", "take", "s-else", "--over", "s-me",
                label="(ends my watcher by the seat)", tail=0)
            try:
                watcher.wait(timeout=100)
                say(f"  watcher ended by itself, exit {watcher.returncode}:")
            except subprocess.TimeoutExpired:
                say(f"  watcher did not end by itself; killing PID tree {watcher.pid}")
                tree_kill(watcher)
                watcher.wait(timeout=20)
            for line in wlog.read_text("utf-8").splitlines():
                say(f"  | {line}")
            seat_row("after the watcher ended, the session that lost the seat", r, me,
                     (("status", "--batch", batch),))
    finally:
        if watcher is not None:
            tree_kill(watcher)
        data = server_entry(r) or {}
        entry = data.get("server")
        if entry:
            key = data.get("key") or entry.get("key")
            req = urllib.request.Request(
                f"http://127.0.0.1:{entry['port']}/api/v1/call/server.stop", data=b"{}",
                headers={"X-Chantier-Board-Key": str(key), "Content-Type": "application/json"},
                method="POST")
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    say(f"  POST server.stop (key <key>) -> {resp.status}")
            except Exception as ex:  # reported, not hidden
                say(f"  POST server.stop failed: {ex!r}; server.json keys: {sorted(data)}")
        try:
            board.wait(timeout=60)
            stopped = True
        except subprocess.TimeoutExpired:
            say(f"  board process still running: PID {board.pid} server entry {entry and entry['pid']}")
        board_log.close()
        left = (server_entry(r) or {}).get("server")
        say(f"  board process ended: {stopped} (exit {board.returncode}); "
            f"server entry left in server.json: {left is not None}")


def main() -> None:
    if RUN.exists():
        sys.exit(f"{RUN} exists; remove it first")
    (RUN / "cfg").mkdir(parents=True)
    (RUN / "home").mkdir()
    only = sys.argv[3:] or ["1", "2", "3", "4", "5", "6", "7", "8"]
    if "1" in only:
        foreman_cell("cell 1: T3 Code own `mcp:<uuid>`, given `<uuid>`", "c1", "t3code",
                     f"mcp:{UUID}", UUID)
    if "2" in only:
        foreman_cell("cell 2: T3 Code own `mcp:launch:<hex>`, given `<hex>`", "c2", "t3code",
                     f"mcp:launch:{HEX}", HEX)
    if "3" in only:
        foreman_cell("cell 3a: T3 Code, the whole own id `mcp:<uuid>`", "c3a", "t3code",
                     f"mcp:{UUID}", f"mcp:{UUID}")
        foreman_cell("cell 3b: T3 Code, the whole own id `mcp:launch:<hex>`", "c3b", "t3code",
                     f"mcp:launch:{HEX}", f"mcp:launch:{HEX}")
        foreman_cell("cell 3c: T3 Code, a delegated child's whole own id", "c3c", "t3code",
                     f"thread:delegated-task:command%3Amcp%3A{UUID}",
                     f"thread:delegated-task:command%3Amcp%3A{UUID}")
    if "4" in only:
        foreman_cell("cell 4: Claude Code, id with no `:`", "c4", "claude", UUID, UUID)
    if "5" in only:
        foreman_cell("cell 5: Copilot, id with no `:`", "c5", "copilot", UUID, UUID)
    if "6" in only:
        foreman_cell("cell 6a: no host, no session id", "c6a", None, None, UUID,
                     chief_host="claude")
        foreman_cell("cell 6b: Claude Code, no session id", "c6b", "claude", None, UUID)
        foreman_cell("cell 6c: T3 Code, no session id", "c6c", "t3code", None, UUID)
        r = opened("c6d", "claude", seat=False)
        say("\n=== cell 6d: no host / no session id, no seat recorded")
        seat_row("no host, no seat", r, env(None, None), (("status",),))
        seat_row("claude with no session id, no seat", r, env("claude", None), (("status",),))
    if "7" in only:
        cells_7()
        open_with_bad_seat()
    if "8" in only:
        cell_8()


main()
