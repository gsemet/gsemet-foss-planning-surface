# CR-725 rebase on origin/main (b554c895)

- Result: rebase done, head 6c183e23ca58c7a49bd8cdb600a0e04730c1b066 (commits bda57118, 504d1787, 6c183e23), worktree clean, no merge commit, nothing pushed.
- Fast gate (as ordered, not `just check`): `just compile`; `just check-types check-limits check-exports check-markers check-boundaries`; `just requirements-lint` -> all pass (two wording warnings: EDIT-139 and EDIT-140 title length).
- Touched tests: 171/171 (eventFanOut, wikiSearchKept, toolbarReq, findBar, findIndex, ownScroll); Chromium with STUDIO_REQUIRE_CHROMIUM=1: findBarReadsInChromium 6/6, findReplaceInChromium 8/8; pytest test_workflows.py and test_changelog_refs.py 147 pass.
- Not run: `just check`, the whole unit suite, PR CI, C10.
- The base moved to Mermaid 13: `npm ci` was run in the worktree (node_modules still had Mermaid 12, so type checks failed).
- open: none

## src/page/modules/findBar.ts, `showCurrent` (commit 2 of 3)

main (CR-723) moved the count line into `countCurrent()`, also used by a Replace all that changes nothing. This branch added, before the count, the placing of matches again after a text node was split (`pageText.placed`).
Kept both: `showCurrent` calls `countCurrent()`, and the placing is now inside `countCurrent()`. So the Replace all path, which also repaints, gets it too: this branch reuses ranges, while main made them again at each paint.
No test covers a comment highlight drawn between a search and a Replace all that changes nothing. 799 lines (limit 800).

## CHANGELOG.md, "## Unreleased" (commit 2 of 3)

All lines kept: the CR-725 `perf:` line first, then main's CR-717 and CR-723 lines and the older ones. No BOM, as before.

## Fixed without a conflict

- `requirements/tiers/log.md`: the auto-merge left no blank line between main's CR-723 entry and the CR-725 heading; one added (in commit 2). `scripts/requirements_log.py --check` passes; one `## 2026-12-28` heading.

## Checked

- SwRS-MDOKFSTUDIO-PREVIEW-042: scenarios S1 to S10, no id twice; main's change to S9 and the new S10 are both there.
- `git range-diff`: commits 1 and 3 identical; commit 2 differs by the resolutions above.

## One write outside `writes:`

`just compile` output was redirected to `../../compile.log` from the worktree (C:/Users/gaeta/Projets/compile.log), then removed in the same command. I did not check first whether a file of that name existed.
