"""Verifier probe of the shipped watch.py: run as an agent runs it, `uv run watch.py`, over pipes.

Usage: probe.py <worktree> <scratch folder>
"""

import hashlib
import queue
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

WT = Path(sys.argv[1])
ROOT = Path(sys.argv[2])
WATCH = WT / "skills" / "review" / "scripts" / "watch.py"


def clean(text):
    return text.replace(str(ROOT), "<S>").replace(str(WT), "<WT>").replace(str(Path.home()), "~")


def say(*parts):
    print(clean(" ".join(str(p) for p in parts)), flush=True)


def write(path, text):
    path.write_bytes(text.encode("utf-8"))


def fresh(name):
    folder = ROOT / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    doc = folder / "doc.md"
    write(doc, "# Title\n\nFirst.\n")
    return folder, doc, folder / "s"


def entry(state, doc):
    return state / hashlib.sha256(str(doc.resolve()).encode("utf-8")).hexdigest()


def listing(state):
    if not state.exists():
        return "(no state folder)"
    return {p.name[:8]: p.read_bytes() for p in sorted(state.iterdir())}


class Run:
    def __init__(self, files, state, *options):
        self.t0 = time.monotonic()
        self.p = subprocess.Popen(
            ["uv", "run", str(WATCH), *map(str, files), "--state-dir", str(state), *options],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.out, self.err = queue.Queue(), queue.Queue()
        for pipe, box in ((self.p.stdout, self.out), (self.p.stderr, self.err)):
            threading.Thread(target=self._read, args=(pipe, box), daemon=True).start()

    @staticmethod
    def _read(pipe, box):
        for line in iter(pipe.readline, b""):
            box.put((time.monotonic(), line.decode("utf-8").rstrip("\r\n")))

    def drain(self, box=None):
        box = box or self.out
        lines = []
        while not box.empty():
            lines.append(box.get())
        return lines

    def lines(self, quiet=1.5, deadline=25):
        """Lines read while the process runs: wait for the first, then until `quiet` s of silence."""
        got = [self.out.get(timeout=deadline)]
        while True:
            try:
                got.append(self.out.get(timeout=quiet))
            except queue.Empty:
                return got

    def end(self, timeout=40):
        code = self.p.wait(timeout=timeout)
        ended = time.monotonic()
        time.sleep(0.5)
        return code, [l for _, l in self.drain()], [l for _, l in self.drain(self.err)], ended

    def tree(self):
        script = (
            "Get-CimInstance Win32_Process | ForEach-Object { \"$($_.ProcessId) $($_.ParentProcessId) $($_.Name)\" }"
        )
        out = subprocess.run(["powershell", "-NoProfile", "-Command", script], capture_output=True, text=True).stdout
        rows = [line.split(" ", 2) for line in out.splitlines() if line.strip()]
        found, grew = {self.p.pid}, True
        while grew:
            grew = False
            for pid, parent, _name in rows:
                if int(parent) in found and int(pid) not in found:
                    found.add(int(pid))
                    grew = True
        return {int(pid): name for pid, _parent, name in rows if int(pid) in found}

    def stop(self):
        if self.p.poll() is None:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.p.pid)], capture_output=True)
        self.p.wait(timeout=20)


def alive(pids):
    out = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout
    running = {int(row.split('","')[1]) for row in out.splitlines() if '","' in row}
    return [pid for pid in pids if pid in running]


def settle(state, doc, deadline=60):
    end = time.monotonic() + deadline
    while not entry(state, doc).exists():
        assert time.monotonic() < end, "watcher did not start"
        time.sleep(0.05)
    time.sleep(0.5)


def head():
    say("\n== 1a one-shot, no --delay, no --stream: one report then exit 0")
    _, doc, state = fresh("a")
    r = Run([doc], state, "--fresh")
    settle(state, doc)
    write(doc, "# Title\n\nSecond.\n")
    saved = time.monotonic()
    code, out, err, ended = r.end()
    say("exit", code, "| ended %.1f s after the save" % (ended - saved))
    say("stdout", out, "| stderr", err)
    say("state holds new content:", entry(state, doc).read_bytes() == doc.read_bytes())

    say("\n== 1b one-shot timeout: exit 3")
    r = Run([doc], state, "--timeout", "2")
    code, out, err, _ = r.end()
    say("exit", code, "stdout", out, "stderr", err)

    say("\n== 1c refusal, one-shot and --stream, missing file and non UTF-8 file, state unchanged")
    bad = doc.parent / "bad.md"
    bad.write_bytes(b"\xff\xfe\x00bad")
    for name in (doc.parent / "missing.md", bad):
        for options in ((), ("--stream",)):
            before = listing(state)
            r = Run([doc, name], state, *options)
            code, out, err, _ = r.end()
            say(options or "(one-shot)", name.name, "exit", code, "| stdout", out, "| stderr", err)
            say("   state unchanged:", listing(state) == before)


def stream():
    say("\n== 2a stream, two saves, one process, flushed through a pipe")
    _, doc, state = fresh("b")
    r = Run([doc], state, "--stream", "--fresh")
    try:
        settle(state, doc)
        pids = r.tree()
        say("process tree:", pids)
        for n, text in enumerate(("# Title\n\nSecond.\n", "# Title\n\nSecond.\n\nThird.\n"), 1):
            write(doc, text)
            saved = time.monotonic()
            got = r.lines()
            say("report %d: first line %.1f s after the save; still running: %s" % (n, got[0][0] - saved, r.p.poll() is None))
            for _, line in got:
                say("   |", line)
            say("   state holds reported content:", entry(state, doc).read_bytes() == doc.read_bytes())
        say("same processes after both:", r.tree() == pids)

        say("\n== 2b stream: a touch, then a change reverted within the delay, print nothing")
        before = listing(state)
        write(doc, doc.read_text(encoding="utf-8"))
        time.sleep(5)
        original = doc.read_bytes()
        write(doc, "# Title\n\nTemporary.\n")
        time.sleep(1.2)
        doc.write_bytes(original)
        time.sleep(6)
        say("lines:", r.drain(), "| running:", r.p.poll() is None, "| state unchanged:", listing(state) == before)

        say("\n== 2c stream: two files saved together give one report with two parts; delete, re-create")
        other = doc.parent / "other.md"
        write(other, "Other.\n")
        r.stop()
        r = Run([doc, other], state, "--stream")
        settle(state, other)
        write(doc, "# Title\n\nBoth.\n")
        write(other, "Both too.\n")
        say("parts:", [l for _, l in r.lines() if l.startswith(("changed:", "deleted:", "no change"))])
        other.unlink()
        say("after delete:", [l for _, l in r.lines()], "| entry removed:", not entry(state, other).exists())
        write(other, "Back.\n")
        say("after re-create:", [l for _, l in r.lines()], "| running:", r.p.poll() is None)

        say("\n== 2d kill the stream (uv parent only, as a TerminateProcess), save, one-shot without --fresh")
        r.stop()
        r = Run([doc], state, "--stream")
        time.sleep(3)
        write(doc, "# Title\n\nBefore the kill.\n")
        r.lines()
        pids = r.tree()
        r.p.kill()
        r.p.wait(timeout=20)
        time.sleep(2)
        say("tree before kill:", pids, "| alive after killing the uv process:", alive(pids))
        write(doc, "# Title\n\nSaved after the kill.\n")
        time.sleep(6)
        say("entry still holds the last report:", entry(state, doc).read_bytes() == b"# Title\n\nBefore the kill.\n")
        one = Run([doc], state)
        code, out, err, _ = one.end()
        say("one-shot exit", code, "stdout", out, "stderr", err)
    finally:
        r.stop()

    say("\n== 2e stream --timeout 6: no change ends with code 3")
    _, doc, state = fresh("c")
    r = Run([doc], state, "--stream", "--fresh", "--timeout", "6")
    code, out, err, ended = r.end()
    say("exit", code, "after %.1f s" % (ended - r.t0), "stdout", out, "stderr", err)
    say("state holds the file:", entry(state, doc).read_bytes() == doc.read_bytes())

    say("\n== 2f stream --timeout 8 restarts at a report")
    _, doc, state = fresh("d")
    r = Run([doc], state, "--stream", "--fresh", "--timeout", "8")
    settle(state, doc)
    time.sleep(2)
    write(doc, "# Title\n\nSecond.\n")
    got = r.lines()
    say("report", "%.1f s after start" % (got[0][0] - r.t0))
    code, out, err, ended = r.end()
    say("exit", code, "| %.1f s after the report, %.1f s after the start" % (ended - got[0][0], ended - r.t0), "stdout", out)


head()
stream()
