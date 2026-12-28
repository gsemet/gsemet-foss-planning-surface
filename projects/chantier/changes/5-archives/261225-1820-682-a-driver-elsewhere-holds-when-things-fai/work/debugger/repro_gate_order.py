"""Run only the E2 block of the gates unit's `gate_parallel` case, in a scratch world.

usage: uv run --no-sync --project <any checkout with a .venv> python repro_gate_order.py <checkout> [--delay] [--fixed]

`--delay` makes CR-104's `gate` wait 6 s after it has released its slot and before it records its
result (in `_finish`, outside the lock), as it may on a loaded machine. No file of the checkout is
changed: the four `gate` commands go through this file (`--shim`), which wraps `_finish` and the
lock and writes when each gate took its slot, freed it and recorded its result.
`--fixed` tries the proposed change of the scenario: the two waiters' suites are held too, and
each is released only once the one before it has recorded.
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve()


def shim() -> None:
    """The CLI of the checkout on PYTHONPATH, traced."""
    from chantier.cli import main
    from chantier.commands import gate
    from chantier.commands.gate_lock import LongGateLock

    trace, delayed = os.environ["REPRO_TRACE"], os.environ.get("REPRO_DELAY_CR")

    def mark(cr, what):
        with open(trace, "a", encoding="utf-8") as f:
            f.write(f"{time.time():.3f} {cr} {what}\n")

    enter, leave, finish, record = (LongGateLock.__enter__, LongGateLock.__exit__,
                                    gate._finish, gate.log_results)

    def entered(self):
        out = enter(self)
        mark(self.cr, "slot-taken")
        return out

    def left(self, *exc):
        leave(self, *exc)
        mark(self.cr, "slot-freed")

    def finishing(g, ran):
        if g.cr == delayed:
            time.sleep(6)
        return finish(g, ran)

    def recorded(g, ran, end):
        record(g, ran, end)
        mark(g.cr, "recorded")

    LongGateLock.__enter__, LongGateLock.__exit__ = entered, left
    gate._finish, gate.log_results = finishing, recorded
    raise SystemExit(main(sys.argv[2:]))


if sys.argv[1] == "--shim":
    shim()

checkout = Path(sys.argv[1]).resolve()
DELAY = "--delay" in sys.argv[2:]
FIXED = "--fixed" in sys.argv[2:]
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, str(checkout / "scenario"))

import run_scenario as s  # noqa: E402

s.ARGS = argparse.Namespace(forge="github", keep=False, verbose=False)
began = time.monotonic()


def e2(w) -> None:
    items = [s.prepare_cr(w, t)[1] for t in ("Par one", "Par two", "Par three", "Par four")]
    slow = w.root / "slow_par.py"
    slow.write_text(
        "import os, sys, time\n"
        "open(os.path.join(os.path.dirname(__file__), 'par_' + sys.argv[1] + '.pid'), 'w')"
        ".write(str(os.getpid()))\nend = time.time() + 180\n"
        "release = os.path.join(os.path.dirname(__file__), 'par_' + sys.argv[1] + '.release')\n"
        "while not os.path.exists(release) and time.time() < end:\n    time.sleep(0.05)\n"
    )
    w.reset()
    w.start(*map(str, items), "--slots", 4, "--default-branch", "main")
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "local_foreman19b", "--epoch", 1)
    s.Foreman(w, epoch=1).turn()
    one, two, three, four = (c["id"] for c in w.batch()["crs"])
    queue = w.state / ".long-gate.queue"
    trace = w.root / "trace.txt"
    w.env["REPRO_TRACE"] = str(trace)
    if DELAY:
        w.env["REPRO_DELAY_CR"] = three

    def release(name):
        (w.root / f"par_{name}.release").touch()

    def spawn(cr, name, hold=True):
        if not hold:
            release(name)
        argv = w.gate_argv(cr, f'"{sys.executable}" "{slow}" {name}')
        argv = [argv[0], str(HERE), "--shim", *argv[3:]]  # drop `-m chantier`
        return subprocess.Popen(argv, cwd=w.work, env=w.env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, encoding="utf-8")

    def tickets():
        return sorted(queue.glob("[0-9]*")) if queue.is_dir() else []

    def wait_tickets(n):
        deadline = time.monotonic() + 45
        while time.monotonic() < deadline and len(tickets()) < n:
            time.sleep(0.05)

    (w.work / "chantier.yaml").write_text("long_gate:\n  parallel: 2\n", encoding="utf-8")
    first = spawn(one, "a1")
    if not s.lock_names(w, f"{one} pid"):
        first.kill()
        raise SystemExit(f"the first gate took no slot: {first.communicate()}")
    second = spawn(two, "a2")
    s.lock_names(w, f"{two} pid", 2) and s.lock_names(w, " pg", 2)
    wait3 = spawn(three, "a3", hold=FIXED)
    wait_tickets(1)
    time.sleep(1.1)
    wait4 = spawn(four, "a4", hold=FIXED)
    wait_tickets(2)
    release("a2")
    if FIXED:
        outs = [second.communicate(timeout=240)]
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline and not (w.root / "par_a3.pid").exists():
            time.sleep(0.05)
        alone = (w.root / "par_a3.pid").exists() and not (w.root / "par_a4.pid").exists()
        print(f"a3 runs and a4 does not: {alone}")
        release("a3")
        outs.append(wait3.communicate(timeout=240))
        release("a4")
        outs.append(wait4.communicate(timeout=240))
    else:
        outs = [p.communicate(timeout=240) for p in (second, wait3, wait4)]
    release("a1")
    outs.append(first.communicate(timeout=240))
    events = (w.folder() / "events.jsonl").read_text("utf-8").splitlines()
    order = [e["cr"] for e in map(json.loads, events) if e["kind"] == "gate"][-4:]
    rows = [x.split() for x in sorted(trace.read_text("utf-8").splitlines())]
    start = float(rows[0][0])
    for at, cr, what in rows:
        print(f"  t+{float(at) - start:6.2f}s {cr} {what}")
    waiters = [cr for _, cr, what in rows if what == "slot-taken" and cr in (three, four)]
    log3 = max((w.at(w.cr(three)["path"]) / "work" / "gates").glob("*.log")).read_text("utf-8")
    print(f"exit codes {[p.returncode for p in (first, second, wait3, wait4)]}; "
          f"waiters took the slot in order {waiters}; gate events recorded in order {order}")
    print(f"{three}'s waiting lines: " + " | ".join(x for x in log3.splitlines() if x.startswith("waiting")))
    print(f"E2's order assertion (events == [{two}, {three}, {four}, {one}]): "
          f"{'PASS' if order == [two, three, four, one] else 'FAIL'}")


tmp = Path(tempfile.mkdtemp(prefix="cs-debugger-"))
config = tmp / "gitconfig"
config.write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n", encoding="utf-8")
os.environ["GIT_CONFIG_GLOBAL"] = str(config)
try:
    world = s.World(tmp)
    world.build()
    e2(world)
finally:
    left = s.remove_tree(tmp)
    print(f"{checkout.name} delay={DELAY} fixed={FIXED}: {time.monotonic() - began:.1f} s; "
          f"scratch {left or 'removed'}")
