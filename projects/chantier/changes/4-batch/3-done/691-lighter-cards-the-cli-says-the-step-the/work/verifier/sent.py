"""Description pass: the line of a Driver on another machine (its size sent), past the maximum.
Records in memory, no scratch project; `sent_context` and `served_to` are set in the process."""

from types import SimpleNamespace

from chantier.commands import context_size as cs
from chantier.core.records import BatchRecord, CrEntry, Lease

cs.observation.sent_context = lambda: 500_000
cs.places.served_to = lambda _cr: True
cs.current_limits = lambda _repo: None
cs._window = lambda _d, _role, auto: auto

lease = Lease(n=2, taken="t", renewed="t", expires="t")
for host in ("t3code", "copilot"):
    c = CrEntry(id="CR-7", agent="a1", lease=lease)
    c.context_limits = {"autocompact": 300000, "maximum": 400000, "layer": "defaults"}
    d = BatchRecord(id="batch-01", host=host, foreman_transcript="uuid-f")
    d.crs = [c]
    print(host, "->", cs.driver_context_line(SimpleNamespace(), d, "a1", c))
