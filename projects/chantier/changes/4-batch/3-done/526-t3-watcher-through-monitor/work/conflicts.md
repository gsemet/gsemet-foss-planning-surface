# CR-526, conflict resolution

Rebase of the one commit `18eb1e0` (old base `b600ec4f`) onto `origin/main` `f2035acc` (CR-525).
New head: `29db946451d2233a16d2f7bebe7044903ecf73fd`. One commit, no merge commit, worktree clean,
not pushed.

## Conflicted hunks (1 file)

`skills/chantier/references/topics/watcher-events-p2.md`, the last two lines (one hunk).

- Line "It ends 2 h after ...": main's wording kept, "neither merged, cancelled nor abandoned"
  (CR-525).
- Line "Then one message ...": CR-526's wording kept (r2, item 2): "start an ended watcher again
  from its last line, never one the seat's move ended; at an expiry, or with no batch running or
  paused, what the host row `run-watcher` says wins." Main had not changed this line.

Both intents survive; no product choice was needed. No BOM before or after; the card is 1,315
bytes with LF endings. `README.md` auto-merged: CR-526's paragraph sits after the T3 Code block.
`git range-diff b600ec4f..18eb1e0 origin/main..HEAD`: the only difference is main's "cancelled nor
abandoned" line inside this card.

## Fast gate, at 29db946 (Windows)

### `just check`: FAIL (exit 1)

Lint passed (ruff format and check, mypy on 560 files, `uv lock --check`, biome). Tests: 2 failed,
2968 passed, 19 skipped.

```text
FAILED skills/chantier/scripts/cli/tests/test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[chief-of-staff]
FAILED skills/chantier/scripts/cli/tests/test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[foreman]
AssertionError: ('foreman', 22643)        assert 22643 <= 22600
brief-bytes role=chief-of-staff bytes=24427   (figure 24400)
error: recipe `test` failed on line 29 with exit code 1
```

`check` stopped before its `release-notes` step. Run on its own, `just release-notes`: pass
(exit 0, "release-notes: docs/release-notes/2026-11-23-v0.15.1/release-notes.md ok").

### `just eval-dry-run`: pass (exit 0)

"dry run: 26 of 26 cases as expected".

Long gate `scenario`: not run (waived, O-44).

## Semantic break, not fixed here

The two failures come from the two changes together, not from the conflicted card (a help topic,
outside the briefs).

| brief | figure | head | over | CR-526's share | main alone (head minus share) |
| --- | --- | --- | --- | --- | --- |
| chief-of-staff | 24400 | 24427 | 27 | +45 | 24382 (computed) |
| foreman | 22600 | 22643 | 43 | +45 | 22598 (computed) |

CR-526's share is its edit of the `run-watcher` row of `references/hosts/claude-code.json`
(measured: means line 1, 137 to 132 bytes; line 3, 87 to 137 bytes). CR-525 grew
`references/foreman.md` and left 2 bytes on the foreman brief (computed).

To pass, either cut at least 43 bytes from those two lines (spec section 5 gives their substance;
`test_host_rows.py` asserts "its longest timeout (30 minutes)" and "At expiry, re-arm"), or raise
the two figures in `test_brief_bytes.py` (its convention, the next 100: 24_500 and 22_700). Either
is a change to the commit beyond conflict resolution: nothing was edited for it.
