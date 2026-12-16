"""pytest plugin: the wall clock of chantier.core.clock answers 2031-06-01 (after any fixed test date)."""
import datetime as _d
from chantier.core import clock

class _DT(_d.datetime):
    @classmethod
    def now(cls, tz=None):
        return _d.datetime(2031, 6, 1, 12, 0, 0, tzinfo=tz or _d.UTC)

clock.datetime = _DT
