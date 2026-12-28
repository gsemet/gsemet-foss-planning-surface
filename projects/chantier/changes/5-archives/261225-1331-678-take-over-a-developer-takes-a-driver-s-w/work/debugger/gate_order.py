"""The `gate_parallel` case of the scenario's gates unit alone, in its own scratch world.

    <worktree>/.venv/Scripts/python.exe -B gate_order.py <tree> [--delay-record SECONDS]

`<tree>` is a checkout of chantier (the CR's worktree, or an export of the base). With
`--delay-record`, the gate of suite `a3` (the first waiter) records its event that much later,
after it released its slot; nothing else changes. Both runs print the order in which the gates
took a slot and the order of their `gate` events.
"""

import argparse
import os
import sys
import time
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("tree")
parser.add_argument("--delay-record", type=float, default=0.0)
opts = parser.parse_args()

tree = Path(opts.tree).resolve()
sys.path.insert(0, str(tree / "scenario"))
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import run_scenario as rs  # noqa: E402

rs.ARGS = argparse.Namespace(forge="github", keep=False, verbose=False, unit=None, jobs=1)

WRAPPER = """
import os, runpy, sys, time
from chantier.commands import gate, gate_lock

LOG, DELAY = os.environ["PROBE_LOG"], float(os.environ["PROBE_DELAY"])
enter, record = gate_lock.LongGateLock.__enter__, gate._log_results

def name():
    return sys.argv[-1]

def entered(self):
    lock = enter(self)
    with open(LOG, "a") as f:
        f.write(f"slot {self.cr} {time.time():.3f}\\n")
    return lock

def recorded(g, ran, end):
    if DELAY and ran[0][0].endswith(" a3"):
        time.sleep(DELAY)
    record(g, ran, end)
    with open(LOG, "a") as f:
        f.write(f"event {g.cr} {time.time():.3f} {ran[0][0].split()[-1]}\\n")

gate_lock.LongGateLock.__enter__, gate._log_results = entered, recorded
runpy.run_module("chantier", run_name="__main__", alter_sys=True)
"""


def case(w):
    wrapper = w.root / "probe_gate.py"
    wrapper.write_text(WRAPPER, encoding="utf-8")
    probe = w.root / "probe.log"
    w.env.update(PROBE_LOG=str(probe), PROBE_DELAY=str(opts.delay_record))
    w.gate_argv = lambda cr, *cmds: [
        sys.executable, str(wrapper), "gate", cr, *map(w.gate_named, cmds)]
    plain = rs.check

    def shown(title, ok, detail=""):
        if title.startswith("E2: the second gate"):
            seen = [x.split() for x in probe.read_text().splitlines()]
            last = [x for x in seen if x[0] == "event"][-4:]
            slots = [x[1] for x in seen if x[0] == "slot"]
            waiters = {x[1] for x in last}
            took = [c for i, c in enumerate(slots) if c in waiters]
            print(f"slot takes, last 4: {took[-4:]}")
            print(f"gate events, last 4: {[x[1] for x in last]}")
            print(f"E2 second check: {'PASS' if ok else 'FAIL'}")
        plain(title, ok, detail)

    rs.check = shown
    try:
        rs.gate_parallel(w)
    finally:
        rs.check = plain


rs.CASES["probe"] = case
rs.UNITS["probe"] = (999, ["github"], ["probe"])
out = Path(__import__("tempfile").mkdtemp(prefix="gate-order-"))
started = time.monotonic()
code = rs.run_unit("probe", "github", out)
print(f"checks: {rs.CHECKS}; failed: {[f[:60] for f in rs.FAILED]}")
print(f"{time.monotonic() - started:.0f} s")
__import__("shutil").rmtree(out, ignore_errors=True)
sys.exit(code)
