"""Probe for flake 2 of CR-591: the scenario's `surface_entry` while `server.json` is rewritten.

One child process rewrites `server.json` through chantier's own `hub.state.modify` (as the hub,
the writer and the server do: read, change one entry, `os.replace`), while this process reads it
with `surface_entry` imported from each `run_scenario.py` named: the worktree's (the head under
test) and the base's (`git show <base>:scenario/run_scenario.py` kept in a scratch folder). The
`server` entry is always in the file: a read that does not see its PID is a reader's artefact.

Run: uv run --no-sync --project <worktree> python probe_surface_entry.py <scratch folder> \
    head=<worktree>/scenario/run_scenario.py base=<scratch>/run_scenario.py
"""

from __future__ import annotations

import importlib.util
import multiprocessing as mp
import shutil
import sys
import time
import types
from collections import Counter
from pathlib import Path

SECONDS = 20.0


def churn(git_dir: str, stop_at: float) -> None:
    from chantier.hub import state

    n = 0
    while time.monotonic() < stop_at:
        n += 1
        state.modify(Path(git_dir), lambda d, n=n: d.__setitem__("hub", {"pid": 1, "tick": n}))


def surface_entry_of(name: str, file: str):
    spec = importlib.util.spec_from_file_location(f"scenario_{name}", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.surface_entry


def main() -> None:
    from chantier.hub import state

    surface = Path(sys.argv[1]).resolve() / "surface"
    readers = {n: surface_entry_of(n, f) for n, f in (a.split("=", 1) for a in sys.argv[2:])}
    git_dir = surface / ".git"
    git_dir.mkdir(parents=True, exist_ok=True)
    state.write_server(git_dir, "127.0.0.1", 1, "probe", "probe")
    world = types.SimpleNamespace(surface=surface)  # all `surface_entry` reads of a World
    stop_at = time.monotonic() + SECONDS
    child = mp.Process(target=churn, args=(str(git_dir), stop_at))
    child.start()
    seen = {name: Counter() for name in readers}
    while time.monotonic() < stop_at:
        for name, read in readers.items():
            found = read(world).get("server", {}).get("pid") is not None
            seen[name]["server pid" if found else "missed server pid"] += 1
    child.join()
    shutil.rmtree(surface)
    print(f"platform {sys.platform}, {SECONDS:.0f} s of reads against one writer process")
    print(f"writer exit code: {child.exitcode}")
    for name, counts in seen.items():
        print(f"{name} surface_entry: {counts['server pid']} reads with the server PID, "
              f"{counts['missed server pid']} missed")


if __name__ == "__main__":
    main()
