# CR-640 round 1, coder A (section 1, CLI)

Paths under `skills/chantier/scripts/cli/`.

## Changes

- `src/chantier/commands/crs.py`: `_patch_pairs`/`_patch_ids` take `zero` (`git log -U0`); `_changed(..., zero=)` and `carry_check` use it for `what == "verdict"` only (the long gate keeps exact ids). Verdict: `-U0` ids equal, then `kept_place` per commit; names the commit (`...differs); the commit is <sha7>` and `moved a change out of its place (commit i of n, <sha7>)`). Fail closed.
- `src/chantier/commands/carry_place.py` (new, crs.py is at the 400-line limit): `kept_place(wt, old, new)`: `-U0` hunks of the old and new commit against `git diff -U0 --no-renames <old parent> <new parent>`; a base hunk that touches the block, a rename, a quoted file name or a failing git: not kept.
- `src/chantier/commands/carry.py`: `move_state`, `base_sha_key`, `recorded_move`, `_inspector_line`, `_no_verdict_line`; `ship_carry` prints, with no verdict: `no new inspector is owed (clean move); the first verifier still is`, or `off: <why>; a delta inspection is owed`, or `off: no state was recorded before this move (...): it is not proved clean; a delta inspection is owed` (none when the head is the one recorded); with a verdict carried: `no new inspector and no new verifier is owed (clean move)`; verdict not carried: extra `off: a delta inspection and a delta verifier pass are owed`. Reads records after the last `ship --conflict` only.
- `src/chantier/commands/driver_notes.py`: `phase <cr> rebase` records `head` and `base_sha` on its `phase` event, only with a clean worktree and a found base.
- `src/chantier/commands/delivery.py`: the `ship` event gets `base_sha` (one line, via `base_sha_key`). Nothing else touched.
- Tests: `tests/test_carry_verdict.py` (new: 11 spec cases parametrized, verdict vs gate, on real repos, + the commit named), `tests/test_carry_moves.py` (new: `ship` after a context-only move with `phase rebase` / with a prior `ship` / with no record; a clean move after a verdict). Existing tests unchanged and green.

## Checklist

- verdict `-U0` + place test, gate exact: done
- `ship_carry` no-verdict case, recorded state: done
- record at `phase rebase` and `ship` (`base_sha`): done
- tests for the carry rows and recorded-state rows: done
- `handback ready` after a context-only move: open: shares `carry_reason` with `ship`, covered through `carry_check` cases; no separate handback test written
- dirty-worktree-no-record at `phase rebase`: open: no test (logic in `move_state`)

## Gate

`just check-changed origin/main`: pass (884 passed, 1 skipped; lint, mypy, release-notes ok) with the other coders' files as they stood at the run.

## Notes for others

- `delivery.py` was exactly 400 lines at base: any added line there trips `test_code_targets` (over 400 lines / `ship` over 50 lines); it passed at my last run with the other coder's edits, so they moved code out.
- Phase event keys `head`/`base_sha` are new; no reader of `phase` events reads `head`.
