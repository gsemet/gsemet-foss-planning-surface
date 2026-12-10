"""Verifier probe, second part: how a stream ends under each way of killing it, and the passed timeout.

Usage: probe2.py <worktree> <scratch folder>
"""

import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
exec((HERE / "probe.py").read_text(encoding="utf-8").split("\nhead()\nstream()")[0])

BEFORE = b"# Title\n\nBefore the kill.\n"
AFTER = "# Title\n\nSaved after the kill.\n"


def started(name):
    """A stream that has reported one save, read directly through its pipes (no reader thread)."""
    _, doc, state = fresh(name)
    p = subprocess.Popen(
        ["uv", "run", str(WATCH), str(doc), "--state-dir", str(state), "--stream", "--fresh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    settle(state, doc)
    doc.write_bytes(BEFORE)
    line = b""
    while line.strip() != b"+Before the kill.":
        line = p.stdout.readline()
        assert line, "stream ended"
    time.sleep(1)
    assert entry(state, doc).read_bytes() == BEFORE
    return p, doc, state


def one_shot(doc, state):
    done = subprocess.run(
        ["uv", "run", str(WATCH), str(doc), "--state-dir", str(state), "--delay", "1", "--timeout", "4"],
        capture_output=True,
        timeout=40,
    )
    say("one-shot without --fresh: exit", done.returncode, "stdout", done.stdout.decode("utf-8").splitlines())


def end(pids):
    for pid in alive(pids):
        subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)


def tree_of(p):
    probe = Run.__new__(Run)
    probe.p = p
    return probe.tree()


def case(title, name, kill, close_pipes):
    say("\n==", title)
    p, doc, state = started(name)
    pids = tree_of(p)
    say("tree:", pids)
    kill(p, pids)
    if close_pipes:
        p.stdout.close()
        p.stderr.close()
    time.sleep(2)
    say("alive 2 s after the kill:", alive(pids))
    write(doc, AFTER)
    time.sleep(7)
    say("alive 7 s after the next save:", alive(pids))
    say("state entry still holds the last report:", entry(state, doc).read_bytes() == BEFORE)
    one_shot(doc, state)
    end(pids)
    say("left after cleanup:", alive(pids))


def kill_tree(p, pids):
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)


def kill_launcher(p, pids):
    p.kill()


def kill_script(p, pids):
    # The innermost python.exe is the interpreter that runs watch.py.
    pythons = [pid for pid, name in pids.items() if name == "python.exe"]
    subprocess.run(["taskkill", "/F", "/PID", str(max(pythons, key=lambda pid: depth(pid)))], capture_output=True)


def depth(pid):
    script = "Get-CimInstance Win32_Process | ForEach-Object { \"$($_.ProcessId) $($_.ParentProcessId)\" }"
    out = subprocess.run(["powershell", "-NoProfile", "-Command", script], capture_output=True, text=True).stdout
    parents = dict(map(int, line.split()) for line in out.splitlines() if line.strip())
    seen, n = set(), 0
    while pid in parents and pid not in seen:
        seen.add(pid)
        pid, n = parents[pid], n + 1
    return n


case("A kill of the whole process tree, as a host stopping a command", "k1", kill_tree, True)
case("B kill of the script's interpreter alone", "k2", kill_script, True)
case("C kill of the launcher alone, the host closing the pipes", "k3", kill_launcher, True)
case("D kill of the launcher alone, the pipes left open and unread", "k4", kill_launcher, False)

say("\n== 2e stream --timeout 6, no change: code 3, counted from the start")
_, doc, state = fresh("c")
r = Run([doc], state, "--stream", "--fresh", "--timeout", "6")
code, out, err, ended = r.end()
say("exit", code, "after %.1f s" % (ended - r.t0), "stdout", out, "stderr", err)
say("state holds the file:", entry(state, doc).read_bytes() == doc.read_bytes())

say("\n== 2f stream --timeout 8 counted again from a report")
_, doc, state = fresh("d")
r = Run([doc], state, "--stream", "--fresh", "--timeout", "8")
settle(state, doc)
time.sleep(2)
write(doc, "# Title\n\nSecond.\n")
got = r.lines()
say("report %.1f s after the start" % (got[0][0] - r.t0))
code, out, err, ended = r.end()
say("exit", code, "| %.1f s after the report, %.1f s after the start" % (ended - got[0][0], ended - r.t0), "stdout", out)
