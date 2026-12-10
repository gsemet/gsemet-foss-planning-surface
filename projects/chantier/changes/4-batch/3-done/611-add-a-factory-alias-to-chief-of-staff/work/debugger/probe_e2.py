"""Runs the scenario's `gate_parallel` case alone, in a temporary workspace removed at the end.

`probe_e2.py <worktree> <delay seconds>`: the gate of the E2 section's third CR (suite `a3`)
sleeps <delay> after it has released its slot and before it records its `gate` events. 0 is the
control. Prints the E2 checks, the order the two waiters' suites started in (the pid files' mtimes:
the real slot order) and the order of the `gate` events (what the check reads).
"""

import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

worktree, delay = Path(sys.argv[1]), float(sys.argv[2])
sys.path.insert(0, str(worktree / "scenario"))
import run_scenario as rs  # noqa: E402

rs.ARGS = SimpleNamespace(forge="github", keep=False, verbose=False)

LATE = (
    "import sys, time\n"
    "from chantier.commands import gate as g\n"
    "from chantier.cli import main\n"
    "real = g._log_results\n"
    "def late(*a):\n"
    f"    time.sleep({delay})\n"
    "    real(*a)\n"
    "g._log_results = late\n"
    "sys.argv[0] = 'chantier'\n"
    "raise SystemExit(main())\n"
)

plain_argv = rs.World.gate_argv


def gate_argv(self, cr, *commands):
    argv = plain_argv(self, cr, *commands)
    if delay and commands[0].endswith(" a3"):
        return [argv[0], "-c", LATE, *argv[3:]]
    return argv


rs.World.gate_argv = gate_argv

real_check = rs.check


def check(name, ok, detail=""):
    if name.startswith(("E2:", "E5:")):
        print("ok  " if ok else "FAIL", name[:90], "" if ok else str(detail)[:60])
    return real_check(name, ok, detail)


rs.check = check


def case(w):
    try:
        rs.gate_parallel(w)
    finally:
        t3, t4 = ((w.root / f"par_{n}.pid").stat().st_mtime for n in ("a3", "a4"))
        print(f"suite a4 (4th CR) started {t4 - t3:+.2f} s after suite a3 (3rd CR)")


rs.CASES["probe"] = case
rs.UNITS["probe"] = (600, ("github",), ["probe"])
out = Path(tempfile.mkdtemp(prefix="cs-probe-out-"))
rs.run_unit("probe", "github", out)
result = json.loads((out / "probe-github.json").read_text("utf-8"))
print(f"delay {delay}: {result['passed']}/{result['checks']} checks, {result['seconds']} s")
print("failed:", [f[:60] for f in result["failed"]])
for p in out.iterdir():
    p.unlink()
out.rmdir()
