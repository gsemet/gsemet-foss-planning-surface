import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "skills/chantier/scripts/cli/tests"))
import chantier, test_ready_line as t
from chantier.commands import driver_checks
from chantier.commands.crs import carry_at, conflict_cut, judged_verdict
from chantier.core.records import CrEntry, EventRecord
print("code:", "worktree" if "worktrees" in chantier.__file__ else "main checkout")
FROM = t.FROM
cases = {
 "no carry": [t.PASS, t._event("verdict", head=FROM, result="VERIFIED")],
 "carry at head": [t.PASS, t._event("verdict", head=FROM, result="VERIFIED"), t._event("carry", head=t.HEAD, verdict_from=FROM)],
 "VERIFIED at head": [t.PASS, t.VERIFIED],
 "NOT VERIFIED at head": [t.PASS, t._event("verdict", head=FROM, result="VERIFIED"), t._event("verdict", head=t.HEAD, result="NOT VERIFIED")],
}
for k, ev in cases.items():
    print(f"[{k}]", t._one(t._batch(t._cr()), ev))
print("[release CR with PR]", t._one(t._batch(t._cr(kind="release")), [t.PASS]))
A, B, OLD = "a"*40, "b"*40, "c"*40
def ev(kind, head, **kw):
    return EventRecord(t="2026-12-02T10:00:00Z", actor="driver", kind=kind, cr="CR-1", head=head, **kw)
base = [ev("ship", A, conflict=True), ev("verdict", A, result="VERIFIED"), ev("carry", A, verdict_from=OLD)]
for name, second in (("same head A", A), ("new head B", B)):
    e = [*base, ev("ship", second, conflict=True)]
    h = second
    print(f"second --conflict ship at {name}: cut={conflict_cut(e)} verdict={'set' if judged_verdict(e) else None} carry={'set' if carry_at(e, A, 'verdict_from') else None}")
