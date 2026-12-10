"""Verifier probe, third part: a stream with no --timeout outlives the one-shot default of 540 s.

Usage: probe3.py <worktree> <scratch folder>
"""

import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
exec((HERE / "probe.py").read_text(encoding="utf-8").split("\nhead()\nstream()")[0])

_, doc, state = fresh("n")
r = Run([doc], state, "--stream", "--fresh")
try:
    settle(state, doc)
    say("tree:", r.tree())
    time.sleep(570)
    say("after %.0f s: running: %s | stdout %s | stderr %s" % (time.monotonic() - r.t0, r.p.poll() is None, r.drain(), r.drain(r.err)))
    write(doc, "# Title\n\nLate.\n")
    saved = time.monotonic()
    got = r.lines()
    say("report %.1f s after a save made then:" % (got[0][0] - saved), [line for _, line in got][-2:])
finally:
    pids = list(r.tree())
    r.stop()
    time.sleep(1)
    say("alive after the stop:", alive(pids))
