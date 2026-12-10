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
