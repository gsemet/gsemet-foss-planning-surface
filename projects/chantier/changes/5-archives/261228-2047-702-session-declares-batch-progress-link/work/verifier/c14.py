"""CR-702 C14, as far as one session can show it: the host is read from this shell's own
environment (no CHANTIER_HOST), on throwaway copies of docs/demo. Keys and paths are redacted.

usage: python -I c14.py <head worktree> <base worktree> <data folder> <step>
  board-first  a Board runs, then `open`
  no-board     no Board: `open`, `seat take`; prints the watcher command to run in the background
  after        reads that watcher's output file (5th argument) and the Board, then stops the Board
"""

from __future__ import annotations

import importlib.util
import os
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("evidence", Path(__file__).with_name("evidence.py"))
e = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)
STEP = sys.argv[4]
# this shell's own host variables, as the T3 Code session got them
HOST = {k: v for k, v in os.environ.items()
        if k.upper().startswith(("T3CODE", "CLAUDE", "AI_AGENT"))}
print("host variables kept from this shell:",
      sorted(k for k in HOST if k.startswith(("T3CODE", "CLAUDECODE", "AI_AGENT"))))
print("CHANTIER_HOST set:", "CHANTIER_HOST" in os.environ)
SEAT = "mcp:" + os.environ["T3CODE_THREAD_ID"].removeprefix("mcp:")


def hide(text: str) -> str:
    return text.replace(SEAT, "mcp:<this thread>").replace(
        os.environ["T3CODE_THREAD_ID"], "<this thread>")


def show(w, r, label):
    print(f"--- {label}: chantier {r.args[0]} (exit {r.code})")
    for line in r.out:
        print("  | " + hide(w.redact(line)))
    for line in r.err[:6]:
        print("  ! " + hide(w.redact(line)))


if STEP == "board-first":
    w = e.World("ca", HOST)
    board = w.start("head", "board", "--host", "127.0.0.1", "--port", str(w.port), "--stop-idle")
    opened = w.cli("head", "open", str(w.ready[0]), "--default-branch", "main")
    show(w, opened, "a Board runs")
    e.check("host detected as t3code from this environment",
            any(" on t3code:" in x for x in opened.out))
    address = e.one_link("C14 (a) the declaration follows open", opened)
    status, headers, _ = w.get(address.split("#")[0], {"Accept": "text/html"})
    print(f"  GET -> {status}, Location: {w.redact(headers.get('Location') or headers.get('location', ''))}")
    e.check("C14 (a) the printed address answers 303 to the project's page", status == 303)
    w.stop()
    board.end()
    e.rmtree(w.data)
elif STEP == "no-board":
    w = e.World("cb", HOST)
    # on the demo's planning surface `open` writes nothing with no watcher (nor at the base): a
    # batch opens with no Board in a project that keeps its changes in its own repository, so the
    # demo's changes are copied into one
    local = w.data / "l" / "mobile-app"
    local.mkdir(parents=True)
    shutil.copytree(w.project / "changes", local / ".agents" / "changes")
    (local / "chantier.yaml").write_text(f"board:\n  port: {w.port}\n", encoding="utf-8")
    (local / "AGENTS.md").write_text("# Mobile app\n", encoding="utf-8")
    w._repository(local, w.data / "lo.git")
    w.project = w.surface = local
    w.ready = [local / ".agents" / "changes" / "3-ready" / "barcode-scan"]
    opened = w.cli("head", "open", str(w.ready[0]), "--default-branch", "main", project=False)
    show(w, opened, "no Board")
    e.check("C14 (b) the batch opens", opened.code == 0)
    e.no_link("C14 (b) open prints none", opened)
    seat = w.cli("head", "seat", "take", SEAT, project=False)
    show(w, seat, "seat take, no Board")
    e.no_link("C14 (b) seat take prints none", seat)
    line = next(x for x in seat.out if x.startswith("watch: not running"))
    command = re.search(r"start in the background: (uvx .*?watch --after \d+)", line).group(1)
    env = {k: w.env[k] for k in ("HOME", "USERPROFILE", "CHANTIER_CONFIG_HOME", "UV_OFFLINE")}
    (w.data / "watch.sh").write_text(
        "".join(f"export {k}='{v}'\n" for k, v in env.items())
        + f"export PYTHONUTF8=1\ncd '{w.project.as_posix()}'\n{command}\n",
        encoding="utf-8", newline="\n",
    )
    print(f"  watcher command: {hide(w.redact(command))}")
elif STEP == "after":
    data = e.DATA / "cb"
    w = e.World.__new__(e.World)
    w.data, w.keys = data, {}
    w.project = w.surface = data / "l" / "mobile-app"
    lines = Path(sys.argv[5]).read_text("utf-8").splitlines()
    watch = e.Result(w, ["watch", "--after", "0"], None, lines, [])
    w.learn_keys()
    show(w, watch, "the watcher's output")
    e.check("C14 (b) the watcher started the Board", any("started the board" in x for x in lines))
    address = e.one_link("C14 (b) the declaration follows the watcher's output", watch)
    status, headers, _ = w.get(address.split("#")[0], {"Accept": "text/html"})
    print(f"  GET -> {status}, Location: {w.redact(headers.get('Location') or headers.get('location', ''))}")
    e.check("C14 (b) the printed address answers 303 to the project's page", status == 303)
elif STEP in ("move-seat", "stop"):
    data = e.DATA / "cb"
    w = e.World.__new__(e.World)
    w.data, w.keys = data, {}
    w.project = w.surface = data / "l" / "mobile-app"
    if STEP == "move-seat":
        # the watcher's own way to end: the seat becomes another session's
        w.env = {k: v for k, v in os.environ.items()
                 if not k.upper().startswith(("CHANTIER", "PYTHON", "VIRTUAL_ENV"))}
        w.env.update(HOME=str(data / "h"), USERPROFILE=str(data / "h"),
                     CHANTIER_CONFIG_HOME=str(data / "h" / "c"), UV_OFFLINE="1", PYTHONUTF8="1",
                     PYTHONDONTWRITEBYTECODE="1", T3CODE_THREAD_ID="mcp:other-thread")
        moved = w.cli("head", "seat", "take", "mcp:other-thread", "--over", SEAT, project=False)
        show(w, moved, "the seat moves, so the watcher ends by itself")
    else:
        w.stop()
print(f"\nFAILED CHECKS: {len(e.failures)}")
for f in e.failures:
    print(f"  - {f}")
