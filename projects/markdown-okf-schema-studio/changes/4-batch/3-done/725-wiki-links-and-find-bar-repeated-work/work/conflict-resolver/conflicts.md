# CR-725 stack restack on CR-730 (5719cf5d)

- Result: rebase done, head 5eb9a89dacbbced4ddcb2c5cb07a79a984af1fbd (commits fcbd6633, 608d1ada, 5eb9a89d), worktree clean, nothing pushed.
- Fast gate (narrow checks only, low memory; not `just check`): `just check-types check-limits check-exports check-markers check-boundaries`; `just requirements-lint`; `requirements_log.py --check requirements/tiers/log.md`; `just compile` -> all pass.
- Tests: `node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1` with STUDIO_REQUIRE_CHROMIUM=1 on the touched files of CR-725 and CR-730: 286/286, 0 skipped; pytest test_workflows.py and test_changelog_refs.py: 147 pass.
- Not run: `just check`, the whole unit suite, PR CI.
- open: none

## CHANGELOG.md, "## Unreleased" (commit 2 of 3)

Both lines kept: the CR-725 `perf:` line first (newest on top), then CR-730's `perf:` line, then the older ones. No BOM, LF, as before.

## Checked

- `requirements/tiers/log.md` (union merge): no blank line dropped; CR-730's entry at the top and the CR-725 entry are whole, each heading has a blank line before it.
- `git range-diff`: commits 1 and 3 identical; commit 2 differs only by the CHANGELOG context.

# Earlier: rebase on origin/main (b554c895), head 6c183e23

## src/page/modules/findBar.ts, `showCurrent` (commit 2 of 3)

main (CR-723) moved the count line into `countCurrent()`, also used by a Replace all that changes nothing. This branch added, before the count, the placing of matches again after a text node was split (`pageText.placed`).
Kept both: `showCurrent` calls `countCurrent()`, and the placing is now inside `countCurrent()`. So the Replace all path, which also repaints, gets it too: this branch reuses ranges, while main made them again at each paint.
No test covers a comment highlight drawn between a search and a Replace all that changes nothing. 799 lines (limit 800).

## CHANGELOG.md, "## Unreleased" (commit 2 of 3)

All lines kept: the CR-725 `perf:` line first, then main's CR-717 and CR-723 lines and the older ones. No BOM, as before.

## Fixed without a conflict

- `requirements/tiers/log.md`: the auto-merge left no blank line between main's CR-723 entry and the CR-725 heading; one added (in commit 2).

## One write outside `writes:`

`just compile` output was redirected to `../../compile.log` from the worktree (C:/Users/gaeta/Projets/compile.log), then removed in the same command. I did not check first whether a file of that name existed.
