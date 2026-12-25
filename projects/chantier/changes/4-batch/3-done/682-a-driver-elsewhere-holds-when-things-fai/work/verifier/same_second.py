"""A pytest plugin: every gate run elsewhere gets the same second in its stamp.

Loaded with `-p same_second`, it makes a fast runner's case certain: two runs of one
process within one second, so with one run id.
"""

import time
import types

import pytest

from chantier.clients import gate_step

STAMP = "%Y%m%d-%H%M%S"


@pytest.fixture(autouse=True)
def _one_second(monkeypatch):
    fake = types.SimpleNamespace(
        **{n: getattr(time, n) for n in dir(time) if not n.startswith("__")}
    )
    fake.strftime = lambda fmt, *a: "20261225-112000" if fmt == STAMP else time.strftime(fmt, *a)
    monkeypatch.setattr(gate_step, "time", fake)
