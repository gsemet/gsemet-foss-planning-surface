"""Real `watch` runs, isolated: a scratch git repository per tree, its own configuration folder,
its own board (started here, stopped here by PID), fake session ids.

argv: <head worktree> <base worktree> <scratch folder> <evidence folder>
"""

import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

head, base, scratch, out = (Path(a) for a in sys.argv[1:5])
py = head / ".venv" / "Scripts" / "python.exe"
SRC = Path("skills/chantier/scripts/cli/src")
HOSTS = {
    "t3code": "T3CODE_THREAD_ID",
    "claude": "CLAUDE_CODE_SESSION_ID",
    "copilot": "COPILOT_AGENT_SESSION_ID",
}
TIMES = "0.5:1:8"  # hub cycle, watcher quiet, watcher idle end (seconds)
LOG: list[str] = []


def clean(text: str) -> str:
    for path, name in ((head, "<head>"), (base, "<base>"), (scratch, "<scratch>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix()):
            text = text.replace(form, name)
    return text


def say(text: str) -> None:
    text = clean(text)
    LOG.append(text)
    print(text, flush=True)


def kill_tree(pid: int) -> None:
    subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)


def run_tree(label: str, tree: Path) -> None:
    proj = scratch / f"p-{label}"
    cfg = scratch / f"cfg-{label}"
    assert not proj.exists() and not cfg.exists(), "scratch left over: remove it first"
    proj.mkdir()
    cfg.mkdir()
    subprocess.run(["git", "init", "-q", str(proj)], check=True)
    (proj / ".agents" / "changes").mkdir(parents=True)
    (proj / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")
    (proj / "chantier.yaml").write_text("events:\n  wake_every: 20s\n", encoding="utf-8")

    def env(host: str, session: str | None) -> dict[str, str]:
        e = {
            k: v
            for k, v in os.environ.items()
            if not k.startswith(("CHANTIER", "T3CODE", "COPILOT", "CLAUDE", "AI_AGENT"))
        }
        e.update(
            PYTHONPATH=str(tree / SRC),
            PYTHONUTF8="1",
            PYTHONUNBUFFERED="1",
            CHANTIER_HOST=host,
            CHANTIER_CONFIG_HOME=str(cfg),
            CHANTIER_HUB_TEST_TIMES=TIMES,
        )
        if session:
            e[HOSTS[host]] = session
        return e

    def cli(host: str, session: str, *args: str, timeout: int = 60) -> tuple[int, str]:
        p = subprocess.Popen(
            [str(py), "-m", "chantier", *args],
            cwd=proj,
            env=env(host, session),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
        )
        try:
            text, _ = p.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            kill_tree(p.pid)
            text, _ = p.communicate()
            return -9, text + f"\n(killed by this script after {timeout} s, PID {p.pid})"
        return p.returncode, text

    def show(host: str, session: str, *args: str, keep: str | None = None) -> str:
        rc, text = cli(host, session, *args)
        shown = text.rstrip("\n")
        if keep:
            shown = "\n".join(ln for ln in shown.split("\n") if keep in ln) or "(no such line)"
        say(f"$ [{host}] chantier {' '.join(args)}\n{shown}\nexit {rc}")
        return text

    def append(host: str) -> None:
        code = (
            "from chantier.core.repo import Repo\n"
            "from chantier.hub import journal\n"
            "journal.append(Repo.find(), [{'type': 'board@1', 'action': 'move', 'items': ['x'],"
            " 'text': 'x', 'wakes': True}], 'board')\n"
        )
        subprocess.run([str(py), "-c", code], cwd=proj, env=env(host, None), check=True)

    def watch(host: str, session: str, args: list[str], event: bool, stop_after: int = 90) -> None:
        p = subprocess.Popen(
            [str(py), "-m", "chantier", "watch", *args],
            cwd=proj,
            env=env(host, session),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
        )
        q: "queue.Queue[str | None]" = queue.Queue()

        def read() -> None:
            assert p.stdout
            for ln in p.stdout:
                q.put(ln.rstrip("\n"))
            q.put(None)

        threading.Thread(target=read, daemon=True).start()
        say(f"$ [{host}] chantier watch {' '.join(args)}" + ("   (one board@1 line appended after its start)" if event else ""))
        start, appended = time.monotonic(), False
        while True:
            try:
                ln = q.get(timeout=1)
            except queue.Empty:
                if time.monotonic() - start > stop_after:
                    kill_tree(p.pid)
                    say(f"(still running after {stop_after} s: killed by this script, PID {p.pid})")
                    break
                continue
            if ln is None:
                break
            say(ln)
            if event and not appended and ln.startswith("watch: p-"):
                time.sleep(1.5)
                append(host)
                appended = True
        p.wait(timeout=30)
        say(f"exit {p.returncode}")

    say(f"\n################ {label}: {subprocess.run(['git', '-C', str(tree), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()}")
    server_json = proj / ".git" / "chantier" / "server.json"

    say("\n======== A. no board running: the ends that name a restart command, none starts a board")
    for host in HOSTS:
        session = f"verify526-{label}-{host}"
        say(f"\n-- host {host}")
        show(host, session, "next", keep="watch:")
        for flags in (["--stream"], []):
            watch(host, session, ["--after", "0", *flags], event=False, stop_after=60)
        seat = proj / ".agents" / "changes" / "seat.json"
        seat.write_text("{ not json", encoding="utf-8")
        for flags in (["--stream"], []):
            watch(host, session, ["--after", "0", *flags], event=False, stop_after=60)
        seat.unlink()
        assert not server_json.exists() or "server" not in json.loads(server_json.read_text(encoding="utf-8")), "a board was started"
    say("server.json holds no server entry after section A: no board was started")

    say("\n======== B. against this script's own board (127.0.0.1, a free port, no UI)")
    blog = open(cfg / "board.log", "w", encoding="utf-8")
    board = subprocess.Popen(
        [str(py), "-m", "chantier", "serve", "--ui", "none", "--host", "127.0.0.1", "--port", "0"],
        cwd=proj,
        env=env("t3code", None),
        stdout=blog,
        stderr=subprocess.STDOUT,
    )
    try:
        entry = None
        for _ in range(120):
            if server_json.exists():
                try:
                    entry = json.loads(server_json.read_text(encoding="utf-8")).get("server")
                except ValueError:
                    entry = None
                if entry:
                    break
            time.sleep(0.5)
        assert entry, "my board did not start"
        say(f"my board: PID {entry['pid']} (started by this script, launcher PID {board.pid}), {entry['host']}:{entry['port']}")
        time.sleep(2)
        for host in HOSTS:
            session = f"verify526-{label}-{host}"
            say(f"\n-- host {host}")
            show(host, session, "seat", "take", session, "--env", "verify", keep="watch:")
            show(host, session, "next", keep="watch:")

            def last() -> str:
                j = proj / ".agents" / "changes" / "forge-journal.jsonl"
                if not j.exists():
                    return "0"
                return str(json.loads(j.read_text(encoding="utf-8").strip().split("\n")[-1])["seq"])

            say("[streaming watcher: one event, then the idle end]")
            watch(host, session, ["--after", last(), "--stream"], event=True)
            say("[plain watcher: the idle end]")
            watch(host, session, ["--after", last()], event=False)
            say("[plain watcher: one event]")
            watch(host, session, ["--after", last()], event=True)
            show(host, session, "seat", "leave", session)
    finally:
        kill_tree(board.pid)
        board.wait(timeout=30)
        blog.close()
        pids = {board.pid}
        if entry:
            pids.add(int(entry["pid"]))
        for pid in sorted(pids):
            listed = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True, errors="replace").stdout
            say(f"my board's PID {pid} still running: {str(pid) in listed.split()}")


def live_board() -> str:
    f = Path("C:/Users/gaeta/Projets/gsemet-foss-planning-surface/.git/chantier/server.json")
    d = json.loads(f.read_text(encoding="utf-8"))
    s = d.get("server") or {}
    return f"the machine's live board (read only): PID {s.get('pid')}, version {s.get('version')}, port {s.get('port')}"


say("before: " + live_board())
ONLY = sys.argv[5]
for label, tree in (("head", head), ("base", base)):
    if label == ONLY:
        run_tree(label, tree)
say("\nafter: " + live_board())
(out / f"watch-lines-{ONLY}.log").write_text("\n".join(LOG) + "\n", encoding="utf-8", newline="\n")
