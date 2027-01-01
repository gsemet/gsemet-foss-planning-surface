"""The Verifier's probe of C29 and D24: the watch over 3 h of quiet, on the tests' clock."""

from __future__ import annotations

from typing import Any

import pytest
from conftest import Surface
from surface_fakes import Run, Surface2, batch_crs

from chantier.forge import times as forge_times
from chantier.forge.watch import END, IDLE

THREE_HOURS = 3 * 3600


@pytest.fixture
def two(surface: Surface, monkeypatch: pytest.MonkeyPatch) -> Surface2:
    return Surface2(surface, monkeypatch)


CASES: list[tuple[str, str, dict[str, Any]]] = [
    ("alpha running", "alpha", {}),
    ("beta running", "beta", {}),
    ("alpha paused, open PR", "alpha", {"status": "paused", "crs": batch_crs("pr-in-draft")}),
    ("nothing open", "alpha", {"status": "paused", "crs": batch_crs("merged")}),
]


@pytest.mark.parametrize(("name", "batch"), [c[1:] for c in CASES], ids=[c[0] for c in CASES])
def test_quiet_for_three_hours(two: Surface2, name: str, batch: dict[str, Any]) -> None:
    two.batch(name=name, **batch)
    watch = two.watch()
    watch.stream = True
    run = Run(watch)
    run.told()
    now, wakes, last = run.now, 0, None
    while now < THREE_HOURS:
        now += 30
        found = watch.poll(now)
        if found in (IDLE, END):
            last = found
            break
        if found:
            wakes += 1
            watch.tell(now)
    lines = watch.lines(last) if last else []
    print(f"\nat {now:.0f} s: end={last} wakes={wakes} wake_s={forge_times.SURFACE_WAKE_S}")
    print(f"last line: {lines[-1] if lines else '(still watching)'}")
