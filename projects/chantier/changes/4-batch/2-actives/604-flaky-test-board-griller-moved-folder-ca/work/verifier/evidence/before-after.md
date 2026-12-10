# CR-604: before and after (Windows 11, Verifier)

Before: the test file of origin/main (912219faa1b1d3f202347547d788a0c6d45a7c0e). After: the head
(508a751f17884492474d59189fb65dfeede16a33). The two trees differ in that one file only, so the
before was run by putting origin/main's copy of it in the CR's worktree, then restoring it.

Reproduce, from the worktree root: add `time.sleep(1.0)` in `griller_standin._move` between
`move_item(...)` and `folder.mkdir()`, then run
`uv run --locked --group dev pytest skills/chantier/scripts/cli/tests/test_board_griller.py -k moved -q`.

| Case | Before | After |
|---|---|---|
| with the sleep | 5 of 5 failed (the `confirm` assertion) | 20 of 20 passed |
| without it, call time, median of 7 | 1.00 s | 1.06 s |

Not visible output: no screenshot.
