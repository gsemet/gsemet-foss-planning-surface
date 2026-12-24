"""The `live --once` check of the scenario's surface-board unit, on the Tasks panel alone.

Renders the real `clients/tui/boxes.tasks` with one working CR and applies the predicate of
`scenario/run_scenario.py` `live_once`, at the CR's STATE_W and at the base's (7).

    <worktree>/.venv/Scripts/python.exe -B live_state_column.py <worktree>
"""

import io
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(sys.argv[1]) / "skills" / "chantier" / "scripts" / "cli" / "src"))

from rich.console import Console

from chantier.clients.tui import boxes

ROW = {"cr": "CR-101", "title": "Board working", "state": "working"}
MODEL = SimpleNamespace(label="", rows=lambda: [("proj", ROW)], now=lambda: None)
cr_width = boxes.STATE_W

for width in (cr_width, 7):
    boxes.STATE_W = width
    out = io.StringIO()
    console = Console(file=out, width=44, color_system=None, legacy_windows=False)
    # the same split as the scenario: c[-2] is the Tasks cell
    console.print(boxes.tasks([MODEL]))  # already a panel
    lines = out.getvalue().splitlines()
    cells = [x.split("│") for x in lines]
    found = [c[-2] for c in cells if len(c) > 2 and c[-2].strip().startswith("working CR-101 ")]
    row = next(x for x in lines if "CR-101" in x)
    print(f"STATE_W={width}: scenario predicate {'PASS' if found else 'FAIL'}; row {row!r}")
