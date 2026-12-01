# CR-530, round 1: the fast gates

Worktree `batch-33-CR-530`, HEAD `2b677586` (CR-528's branch, not rebased), with the round's
changes uncommitted (22 files, +361 −127).

| Gate | Command, as run in the worktree | Result |
| --- | --- | --- |
| check | `just check` | exit 0: release notes ok, ruff format and check clean, mypy clean, `3019 passed, 19 skipped in 299.52s` |
| eval dry run | `just eval-dry-run` | exit 0: `dry run: 26 of 26 cases as expected` (took 416 s) |

The full logs: `work/scratch/just-check.log`, `work/scratch/eval-dry-run.log`.

Focused runs, before the full gate (`uv run --locked --group dev pytest -q -n auto -p no:cacheprovider …`):

- `tests/test_release_carries.py tests/test_order_drop_to.py`: 76 passed in 17.59 s;
- `tests/test_release_rail.py tests/test_carry_ship.py tests/test_gate_carry.py`: 45 passed in 41.44 s;
- `tests/test_hold_live.py tests/test_park_back.py tests/test_park.py`: 39 passed in 8.46 s.

Not run: the long gate (waived, O-11, stack: validated by CR-544) and `scenario`.
