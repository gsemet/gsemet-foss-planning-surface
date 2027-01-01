"""CR-702 matrix probe: each host cell on a Board's start and on `open`, by the real CLI of the
base (main checkout at origin/main) and of the head (the CR's worktree), on a throwaway copy of
docs/demo. Run with the worktree's python. Keys, ports and local paths are redacted in all output.

usage: probe.py <worktree> <base checkout> <scratch>
"""

from __future__ import annotations

import json
import os
import queue
import re
import shutil
import stat
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HEAD_ROOT, BASE_ROOT, SCRATCH = (Path(a).resolve() for a in sys.argv[1:4])
ROOTS = {"base": BASE_ROOT, "head": HEAD_ROOT}
CELLS = {
    "1": ("T3CODE_THREAD_ID", {"T3CODE_THREAD_ID": "mcp:probe-thread"}),
    "2": ("CHANTIER_HOST=t3code", {"CHANTIER_HOST": "t3code"}),
    "3": ("Claude Code", {"CLAUDECODE": "1", "CLAUDE_CODE_ENTRYPOINT": "cli"}),
    "4": ("Copilot", {"COPILOT_CLI": "1"}),
    "5": ("no host (bare terminal)", {}),
}
STRIPPED = ("T3CODE", "CLAUDE", "COPILOT", "CHANTIER", "AI_AGENT", "VIRTUAL_ENV", "PYTHON")


def rmtree(path: Path) -> None:
    def writable(func, target, _exc):
        os.chmod(target, stat.S_IWRITE)
        func(target)

    if path.exists():
        shutil.rmtree(path, onerror=writable)


def environment(data: Path, extra: dict[str, str]) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(STRIPPED)}
    home = data / "h"
    (home / "nt").mkdir(parents=True, exist_ok=True)
    env.update(
        HOME=str(home),
        USERPROFILE=str(home),
        CHANTIER_CONFIG_HOME=str(home / "c"),
        CHANTIER_CLAUDE_PROJECTS=str(home / "nt"),
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
        GIT_AUTHOR_NAME="demo",
        GIT_AUTHOR_EMAIL="demo@example.com",
        GIT_COMMITTER_NAME="demo",
        GIT_COMMITTER_EMAIL="demo@example.com",
    )
    env.update(extra)
    return env


def git(env: dict[str, str], cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "core.autocrlf=false", *args],
        cwd=cwd,
        env=env,
        check=True,
        capture_output=True,
    )


def repository(env: dict[str, str], folder: Path, origin: Path) -> None:
    git(env, folder, "init", "-q", "-b", "main")
    git(env, folder, "add", "-A")
    git(env, folder, "commit", "-q", "--allow-empty", "-m", "demo")
    git(env, folder.parent, "init", "-q", "--bare", "-b", "main", str(origin))
    git(env, folder, "remote", "add", "origin", str(origin))
    git(env, folder, "push", "-q", "-u", "origin", "main")
    git(env, folder, "remote", "set-head", "origin", "main")


def make_surface(data: Path, env: dict[str, str]) -> Path:
    surface = data / "s"
    shutil.copytree(HEAD_ROOT / "docs" / "demo", surface)
    ready = surface / "projects" / "mobile-app" / "changes" / "3-ready" / "barcode-scan"
    spec = ready / "03-change-spec.md"
    assert not spec.exists()
    spec.write_text("# Barcode scan\n\nDo it.\n", encoding="utf-8")
    repository(env, surface, data / "o.git")
    project = surface / "projects" / "mobile-app"
    (project / ".repo").mkdir()
    repository(env, project / ".repo", data / "r.git")
    with (surface / ".git" / "info" / "exclude").open("a", encoding="utf-8") as f:
        f.write("\n.repo/\n.worktrees/\n")
    return project


def redact(text: str, data: Path, root: Path) -> str:
    for folder, shown in ((data, "<data>"), (root, "<plugin>")):
        for form in (str(folder), folder.as_posix(), str(folder).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), shown, text, flags=re.I)
    return text


def shape(line: str) -> str:
    """A line with what differs between two runs masked: keys, ports, process ids."""
    line = re.sub(r"(127\.0\.0\.1|localhost):\d+", r"\1:<port>", line)
    line = re.sub(r"\?k=[^&#\s]+", "?k=<key>", line)
    line = re.sub(r"\d{6}-\d{4}", "<stamp>", line)
    return re.sub(r"\b(PID|pid) \d+", r"\1 <pid>", line)


def show(line: str, keys: dict[str, str]) -> str:
    for value, name in keys.items():
        line = line.replace(value, name)
    return line


def start_board(exe: Path, project: Path, env: dict[str, str]):
    proc = subprocess.Popen(
        [str(exe), "--project", str(project), "board",
         "--host", "127.0.0.1", "--port", "0", "--stop-idle"],
        cwd=project,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
    )
    lines: queue.Queue = queue.Queue()

    def read() -> None:
        for line in proc.stdout:
            lines.put(line.rstrip("\n"))
        lines.put(None)

    threading.Thread(target=read, daemon=True).start()
    got: list[str] = []
    deadline = time.time() + 90
    quiet = 0.0
    while time.time() < deadline:
        try:
            line = lines.get(timeout=0.5)
        except queue.Empty:
            quiet += 0.5
            # the start lines come at once: 4 s of silence after the address line ends them
            if quiet >= 4 and any(x.startswith("board on ") for x in got):
                break
            continue
        quiet = 0.0
        if line is None:
            break
        got.append(line)
    return proc, got, lines


def stop_board(proc, got: list[str], project: Path, surface: Path) -> str:
    address = next((x.split()[2] for x in got if x.startswith("board on ")), None)
    if address is None:
        proc.wait(timeout=30)
        return f"no board came up, process ended exit={proc.returncode}"
    parts = urlsplit(address)
    key = parse_qs(parts.query)["k"][0]
    base = f"{parts.scheme}://{parts.netloc}"
    request = urllib.request.Request(
        f"{base}/api/v1/call/board.stop",
        data=b"{}",
        method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        status = answer.status
    proc.wait(timeout=60)
    try:
        urllib.request.urlopen(f"{base}/", timeout=5)
        silent = "STILL ANSWERS"
    except OSError:
        silent = "address silent"
    entries = [
        p
        for p in surface.rglob("chantier/board.json")
        if "board" in json.loads(p.read_text("utf-8"))
    ]
    record = "STILL RECORDED" if entries else "no board entry in board.json"
    return f"board.stop {status} with <key>; process exit={proc.returncode}; {silent}; {record}"


def run_cell(cell: str, side: str) -> dict:
    _, extra = CELLS[cell]
    data = SCRATCH / "m" / cell
    rmtree(data)
    data.mkdir(parents=True)
    env = environment(data, extra)
    project = make_surface(data, env)
    root = ROOTS[side]
    exe = root / ".venv" / "Scripts" / "chantier.exe"
    out: dict = {}
    proc, got, _ = start_board(exe, project, env)
    try:
        ready = project / "changes" / "3-ready" / "barcode-scan"
        done = subprocess.run(
            [str(exe), "--project", str(project), "open", str(ready), "--default-branch", "main"],
            cwd=project,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )
    finally:
        out["stop"] = stop_board(proc, got, project, data / "s")
    keys: dict[str, str] = {}
    for line in got:
        if found := re.search(r"\?k=([^&#\s]+)", line):
            name = "<key>" if line.startswith(("board on ", "on this machine")) else "<read key>"
            keys.setdefault(found.group(1), name)
    out["keys"] = keys
    out["board_raw"] = got
    out["open_raw"] = done.stdout.splitlines()
    out["board"] = [redact(x, data, root) for x in got]
    out["open"] = [redact(x, data, root) for x in done.stdout.splitlines()]
    out["open_err"] = [redact(x, data, root) for x in done.stderr.splitlines()]
    out["open_exit"] = done.returncode
    rmtree(data)
    return out


def judge_link(raw: list[str], board_raw: list[str]) -> list[str]:
    """What the declared address holds, checked against the Board's own start lines."""
    at = [i for i, x in enumerate(raw) if x.startswith("progress link: ")]
    if len(at) != 1:
        return [f"progress link lines: {len(at)}"]
    address = raw[at[0]].removeprefix("progress link: ")
    parts = urlsplit(address)
    query = parse_qs(parts.query)
    read = next(x for x in board_raw if x.startswith("read-only: ")).split()[1]
    private = next(x for x in board_raw if x.startswith("board on ")).split()[2]
    read_parts = urlsplit(read)
    return [
        f"instruction on the line above: {raw[at[0] - 1].startswith('On its own line')}",
        f"address:port equals the read-only line's: {parts.netloc == read_parts.netloc}",
        f"k equals the read-only line's: {query['k'] == parse_qs(read_parts.query)['k']}",
        f"k differs from the private key: {query['k'] != parse_qs(urlsplit(private).query)['k']}",
        f"p: {query.get('p')}",
        f"ends with #t3progress: {address.endswith('#t3progress')}",
        f"query names: {sorted(query)}",
    ]


def without_link(lines: list[str]) -> list[str]:
    return [
        x for x in lines if not x.startswith(("progress link: ", "On its own line in your thread"))
    ]


def main() -> None:
    for side, root in ROOTS.items():
        python = root / ".venv" / "Scripts" / "python.exe"
        where = subprocess.run(
            [str(python), "-I", "-c", "import chantier;print(chantier.__file__)"],
            capture_output=True,
            text=True,
        ).stdout.strip()
        sha = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip()
        print(f"{side}: {sha} imports {redact(where, SCRATCH, root)}")
    for cell, (name, extra) in CELLS.items():
        print(f"\n===== cell {cell}: {name}; env set: {extra}")
        base, head = run_cell(cell, "base"), run_cell(cell, "head")
        for side, run in (("base", base), ("head", head)):
            print(f"--- {side} board start (stop: {run['stop']})")
            for line in run["board"]:
                print("  | " + show(line, run["keys"]))
            print(f"--- {side} open: exit={run['open_exit']}")
            for line in run["open"]:
                print("  | " + show(line, run["keys"]))
            for line in run["open_err"]:
                print("  ! " + show(line, run["keys"]))
        for what in ("board", "open"):
            b, h = [shape(x) for x in base[what]], [shape(x) for x in head[what]]
            added = [x for x in h if x.startswith(("progress link: ", "On its own line"))]
            print(
                f">>> {what}: head equals base: {b == h}; head without the two link lines equals "
                f"base: {without_link(h) == b}; link lines in base: "
                f"{len([x for x in b if 'progress link' in x])}; in head: {len(added)}; "
                f"'#t3progress' in head: {sum('#t3progress' in x for x in h)}"
            )
            if len(added):
                print(f">>> {what} link: {judge_link(head[what + '_raw'], head['board_raw'])}")
        print(
            f">>> open exit base={base['open_exit']} head={head['open_exit']}; stderr equal: "
            f"{[shape(x) for x in base['open_err']] == [shape(x) for x in head['open_err']]}"
        )
        sys.stdout.flush()
    rmtree(SCRATCH / "m")
    print(f"\nscratch data removed: {not (SCRATCH / 'm').exists()}")


main()
