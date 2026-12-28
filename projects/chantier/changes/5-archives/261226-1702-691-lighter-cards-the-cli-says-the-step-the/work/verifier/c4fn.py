"""C4, supporting only (no scratch project): the shipped `driver_step`, which `next` prints, on
records built in memory, with a named long gate and with none. Run by head's and base's Python."""

from pathlib import Path

import chantier
from chantier.core.records import BatchRecord, CrEntry, EventRecord, Lease
from chantier.status.advice import Facts, driver_step

H = "a" * 40
T = "2020-01-01T00:00:00Z"
PR = "https://github.com/o/r/pull/1"
lease = Lease(n=2, taken=T, renewed=T, expires="2999-01-01T00:00:00Z")
c = CrEntry(id="CR-1", order=1, status="working", round=1, lease=lease, pr=PR, head=H,
            branch="chantier/cr-1", worktree="/wt/cr-1")
d = BatchRecord(id="batch-01", status="running", slots=2, foreman_epoch=3, crs=[c])


def ev(kind: str, **kw: str) -> EventRecord:
    return EventRecord(t=T, actor="driver", kind=kind, cr="CR-1", **kw)


print("code:", Path(chantier.__file__).parents[5].parent.name)
for gates in (("tests",), ()):
    events = [ev("round", wt_head="b" * 40)]
    events += [ev("gate", head=H, result="pass")] if gates else []
    events += [ev("verdict", head=H, result="VERIFIED")]
    print(f"gates={gates}:", driver_step(d, c, events, Facts(H, False, H, "origin", gates)))
