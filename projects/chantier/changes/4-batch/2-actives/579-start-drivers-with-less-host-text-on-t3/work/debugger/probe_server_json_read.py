"""Probe for 'one process serves the surface' (surface-board, one_board).

One child process rewrites `server.json` through chantier's own `hub.state.modify` (as the hub,
the writer and the server do: read, change one entry, `os.replace`), while this process reads
the file the way the scenario's `surface_entry` does (a plain `Path.read_text`, any OSError or
ValueError read as `{}`) and the way chantier's own readers do (`hub.state.read`, retried on a
Windows sharing violation). The `server` entry is always present in the file: any read that
does not see it is a reader's artefact.

Run: uv run --no-sync --project <checkout> python probe_server_json_read.py <scratch folder>
"""

from __future__ import annotations

import json
import multiprocessing as mp
import sys
import time
from collections import Counter
from pathlib import Path

SECONDS = 20.0


def churn(git_dir: str, stop_at: float) -> None:
    from chantier.hub import state

    n = 0
    while time.monotonic() < stop_at:
        n += 1
        state.modify(Path(git_dir), lambda d, n=n: d.__setitem__("hub", {"pid": 1, "tick": n}))


def scenario_surface_entry(file: Path) -> dict:
    """A copy of scenario/run_scenario.py's `surface_entry` body."""
    try:
        return json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def main() -> None:
    from chantier.hub import state

    git_dir = Path(sys.argv[1]).resolve()
    git_dir.mkdir(parents=True, exist_ok=True)
    state.write_server(git_dir, "127.0.0.1", 1, "probe", "probe")
    file = state.path(git_dir)
    stop_at = time.monotonic() + SECONDS
    child = mp.Process(target=churn, args=(str(git_dir), stop_at))
    child.start()
    raw, ours, why = Counter(), Counter(), Counter()
    while time.monotonic() < stop_at:
        try:
            json.loads(file.read_text(encoding="utf-8"))
            raw["seen"] += 1
        except (OSError, ValueError) as e:
            why[type(e).__name__ + (f" winerror={getattr(e, 'winerror', None)}" if isinstance(e, OSError) else "")] += 1
        raw["no server pid" if scenario_surface_entry(file).get("server", {}).get("pid") is None else "server pid"] += 1
        ours["no server pid" if state.read(git_dir).get("server", {}).get("pid") is None else "server pid"] += 1
    child.join()
    print(f"platform {sys.platform}, {SECONDS:.0f} s of reads against one writer process")
    print(f"scenario surface_entry: {dict(raw)}")
    print(f"  its failures by type: {dict(why)}")
    print(f"chantier hub.state.read: {dict(ours)}")


if __name__ == "__main__":
    main()
