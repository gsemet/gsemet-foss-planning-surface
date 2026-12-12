"""CR-618 long gate at 322f6b5. Writes nothing in the worktree; scenario worlds are temporary.
Run with the .venv python of the worktree under test, with -B:

  probe.py <worktree> cases                       names in UNITS that CASES lacks
  probe.py <worktree> unit <out> [--register] <case>...
                                                  those cases only, as the surface-board unit runs
  probe.py <worktree> net                         the watcher's net across `order merged` (no server)
"""

import argparse
import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
worktree, mode, rest = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]


def scenario():
    sys.path.insert(0, str(worktree / "scenario"))
    import run_scenario as rs

    rs.ARGS = argparse.Namespace(verbose=False, keep=False, forge="github")
    return rs


if mode == "cases":
    rs = scenario()
    missing = [(u, c) for u, (_, _, cases) in rs.UNITS.items() for c in cases if c not in rs.CASES]
    print("in UNITS but not in CASES:", missing)
    print("def seatless_griller exists:", callable(getattr(rs, "seatless_griller", None)))
elif mode == "unit":
    out = Path(rest.pop(0))
    out.mkdir(parents=True, exist_ok=True)
    rs = scenario()
    if "--register" in rest:
        rest.remove("--register")
        rs.CASES["seatless_griller"] = rs.seatless_griller
    rs.UNITS["surface-board"] = (780, ["github"], rest)
    code = rs.run_unit("surface-board", "github", out)
    print((out / "surface-board-github.json").read_text(encoding="utf-8"))
    sys.exit(code)
elif mode == "net":
    import chantier
    from chantier.hub import autostart, watch_net

    print("code under test:", Path(chantier.__file__).parents[5].parent.name)

    def row(cr, n, at):
        url = f"https://github.com/acme/demo/pull/{n}"
        return {"cr": cr, "pr": url, "why": "merged", "merged_at": at,
                "merged_into": {"branch": "main", "cr": None}, "landed_with": None}

    rows = [row("CR-102", 911, "2026-11-16T10:01:00Z"), row("CR-103", 912, "2026-11-16T10:01:30Z"),
            row("CR-105", 914, "2026-11-16T10:03:00Z")]
    crs = [NS(id=c, status="queued", no_pr=None) for c in ("CR-102", "CR-103", "CR-105")]
    autostart.open_record = lambda repo: NS(crs=crs)
    board = NS(recorded=lambda g: ({"host": "127.0.0.1", "port": 1}, "k"),
               prs=lambda *a: (200, {"ok": True, "data": {"batch": "batch-01", "rows": rows}}))
    net = watch_net.Net()
    net.ask(board, NS(git_dir=None), "demo", 0.0)  # the check falls before the first `order merged`
    for c in crs:
        c.status = "merged"  # the scenario's three `order merged`, then the board write
    held = net.take()
    print(f"lines told after all three are recorded: {len(held)}")
    for x in held:
        print(" ", x)
