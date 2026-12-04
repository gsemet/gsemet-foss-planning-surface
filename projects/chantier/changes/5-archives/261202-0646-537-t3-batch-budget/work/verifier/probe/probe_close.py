"""Print `close`'s lines and the archive's cost fields on the prepared t3code world of the tests
(every id made up): one batch read whole, one with its steering thread gone from the store."""
import json
import pytest
from test_cost_t3code import _steer_gone, world  # noqa: F401 - the fixture


@pytest.mark.parametrize("gone", [False, True])
def test_print_close(world, gone):  # noqa: F811
    if gone:
        _steer_gone(world)
    w = world
    for i, cr in enumerate(w.ids, 1):
        assert w.chantier("order", "drop", cr, "--note", "trash")[0] == 0
        assert w.chantier("cancel", cr, "--epoch", "1")[0] == 0
        assert w.chantier("order", "done", f"O-{i}", "--epoch", "1")[0] == 0
    assert w.chantier("pause", "--epoch", "1")[0] == 0
    code, out, err = w.chantier("close", "--yes")
    print(f"\n=== steering thread gone from the store: {gone}; close --yes exit={code}")
    for line in out:
        print("  |", line) if not line.startswith(("the trashed","kept","closed","0 CRs","retro","record")) else None
    data = json.loads((w.repo / ".agents/changes/5-archives/batches/batch-01.json").read_text(encoding="utf-8"))
    print("cost_usd:", data.get("cost_usd"), "| cost_cause:", data.get("cost_cause"))
    r = data.get("cost_receipt")
    print("cost_receipt:", json.dumps(r)); print("cost_receipt keys:", sorted(r) if isinstance(r, dict) else r, "| unknown:", (r or {}).get("unknown"))
