# CR-607 rebase onto chantier/batch-35/cr-606-document-the-prefixed-and-unprefixed-for

Onto 475a7677. One commit replayed: fb5120ee is now 56cdccf5. No merge commit, nothing pushed.

## Conflicted hunk

`skills/chantier/scripts/cli/tests/test_help_topics.py`, `_FIGURES` (one hunk, three lines):

| figure | base side (475a7677) | CR-607 side (fb5120ee) | kept |
|---|---|---|---|
| stack-record | 1456 | 1598 | 1598 (CR-607's card change) |
| stack-gate | 1477 | 1539 | 1539 (CR-607's card change) |
| local-gate | 1415 | 1580 | 1580 (CR-607's card change) |
| main-checkout | 3257 | 3271 | 3257 (the base's card change; CR-607 did not touch it) |

The four kept figures equal what `help <topic> --host claude` prints on the rebased cards.
Five figures outside the hunk are above the printed size (lease, sync, orders, merge-gaps,
host-turn-end); the test allows that (at most), so they are left as they are.

## Fast gate

`just check-changed chantier/batch-35/cr-606-document-the-prefixed-and-unprefixed-for`

Result: FAILED (exit 1). ruff, mypy, uv lock and biome passed; tests: 1335 passed, 1 skipped, 1 failed.

```
FAILED skills/chantier/scripts/cli/tests/test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle
AssertionError: src\chantier\commands\facts.py: over 400 lines
```

The recipe stopped before its `release-notes` step; `just release-notes` run alone passed.

## Cause (not fixed here)

`commands/facts.py` merged with no textual conflict but is now 405 lines. Each side was under the
limit alone: common base 359, the base branch 381 (bd9f403a added `log`), CR-607 before the rebase
383 (`_carried_from`, `_gate_box`), together 405. It needs at least 5 lines moved out of the file, a
code change beyond this rebase (and a commit, which this role does not make). For a Coder: move
`_carried_from`, `_gate_box` and `_carried_lines` to a new module beside `facts.py`, or move `log`
out of it (its declaration in `declare/` follows), then run the gate above again.

# CR-607 rebase onto chantier/batch-35/cr-609-stack-lease-a-clear-refusal-on-ship-gate

Onto 0a0f7d73. One commit replayed: 9c1d894a is now 391df3e7. No merge commit, nothing pushed.
Both intents are kept. No other change was needed: the merged result passes the gate as it is.

## Conflicted hunks

`skills/chantier/scripts/cli/src/chantier/status/due.py`, imports (one hunk): kept both,
`from chantier.commands.crs import Across` (CR-607) and
`from chantier.core import lease_stack, leases, no_pr` (CR-609). The rest of the file merged on its
own: CR-609's stack restart route in `_reclaims`, CR-607's `owed_runs` and `_top_owes`.

`skills/chantier/scripts/cli/tests/test_help_topics.py`, `_FIGURES` (one hunk, three lines):

| figure | CR-609 side (0a0f7d73) | CR-607 side (9c1d894a) | kept |
|---|---|---|---|
| stack-restack | 3778 | 3920 | 3920 (CR-607's card change) |
| stack-make | 3365 | 3383 | 3427 (both card changes) |
| stack-record | 1456 | 1598 | 1598 (CR-607's card change) |
| stack-gate | 1521 | 1539 | 1583 (both card changes) |

Every figure of the hunk equals what `help <topic> --host claude` prints on the merged cards, as do
the ones that merged without conflict (lease=3269, conflicts=5073, retake=7412 and the others).
Four figures outside the hunk are above the printed size (sync, orders, merge-gaps, host-turn-end);
the test allows that (at most), so they are left as they are.

## Fast gate

`just check-changed chantier/batch-35/cr-609-stack-lease-a-clear-refusal-on-ship-gate`

Result: PASSED (exit 0) at 391df3e7: ruff, mypy, uv lock, biome and release-notes passed; tests:
1338 passed, 1 skipped (79 of 225 test files selected). It also passed on the staged tree before
`git rebase --continue`. Log: `work/scratch/conflict_check_changed.log`.
