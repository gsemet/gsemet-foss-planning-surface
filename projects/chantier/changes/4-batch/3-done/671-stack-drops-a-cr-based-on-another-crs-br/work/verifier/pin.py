"""The Verifier's wrapper: `chantier` with the clock pinned to $PROBE_CLOCK (core.clock.fix, what
`--clock` uses), or, with `--look`, one read of the Chief of Staff's watcher of a stack overdue
(`forge.watch_stack.Look`, a fresh one each time: a restarted watcher)."""

import os
import runpy
import sys

from chantier.core import clock

if os.environ.get("PROBE_CLOCK"):
    clock.fix(os.environ["PROBE_CLOCK"])
if sys.argv[1:] == ["--look"]:
    from chantier.core.repo import Repo
    from chantier.forge.watch_stack import Look

    look = Look()
    look.read(Repo.find(), 0.0, True)
    print("\n".join(x for x in look.take() if "overdue" in x) or "(no stack overdue line)")
else:
    runpy.run_module("chantier", run_name="__main__")
