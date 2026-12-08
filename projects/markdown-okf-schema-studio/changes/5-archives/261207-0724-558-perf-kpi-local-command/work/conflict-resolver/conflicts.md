# CR-558 rebase onto origin/main (a6209bf6)

Result: 253ce719ae7c353bc32e4a1a8157d2b271524c3b is now 15489320e9b06f61cd529a35a01591228d289d65
(2 commits: 5c5f7c50, was cf61084f; 15489320, was 253ce719). No merge commit, tree clean, commit
messages unchanged. Not pushed.

## Conflicted hunks

One hunk, in commit 2/2, `AGENTS.md`, "Main targets".

- Base side: the Requirements bullet now says `requirements-update` handles "log dates, coverage
  and navigation" and lists `just requirements-ids-check [BASE]`.
- CR side: a new `just perf-kpi` bullet above the old Requirements bullet.
- Choice: the CR's `just perf-kpi` bullet, then the base's Requirements bullet. The CR did not
  change the Requirements text (it was only context in its diff), so nothing of either side is lost.
- No BOM before or after.

The other files of both commits merged without conflict.

## Fast gate

The project's rules name no fast gate by that name. Run in its place, on 15489320:

- `just check` (with `--justfile` and `--working-directory` set to the worktree): `check: passed`,
  all 15 steps passed, 254.1 s. The tree was still clean afterwards.
- `just requirements-ids-check` (same options): `passed (0 ids added, 23 refs compared)`.

Not run: `just preflight` and any real VS Code window test. The `preflight-253ce719.log` gate and
the CI results at 253ce719 do not cover the new head.
