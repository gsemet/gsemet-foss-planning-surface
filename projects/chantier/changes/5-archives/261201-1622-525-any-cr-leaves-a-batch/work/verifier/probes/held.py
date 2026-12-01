"""A granted release handed back ready, in each batch mode: the `handed back:` line."""
from chantier.core.release_records import ReleaseGrant
from test_ready_line import _batch, _cr, _lines

for mode in ("parallel", "series", "stack"):
    alpha = _cr(1, status="merged")
    rel = _cr(2, kind="release", after=["CR-1"], grant=ReleaseGrant(autonomous=1))
    (line,) = _lines(_batch(alpha, rel, mode=mode))
    print(f"{mode}: {line}")
