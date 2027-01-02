# CR-710 on 031d0945: log spacing fixed
result: head 7ec2700a, 3 commits (5c4cf308, ecc273a7, 7ec2700a), messages unchanged, tree clean, nothing pushed
gate: `uv run --no-sync --group requirements python scripts/requirements_log.py --check <log.md of the commit>` passed at each of the 3 commits
not run: any build or test (order), `npx tsc --noEmit` included
change: one blank line before "Two scenario rows of the MyST area" in requirements/tiers/log.md, inside the last commit (was 33a1cac8); the two others untouched
method: `git rebase -i HEAD~1` with that commit marked `edit`, `git add` of the log, `--continue`
the rebase onto 031d0945 itself was done before this run: its hunks are not recorded here
open: none

## Earlier: CR-710 stacked on CR-708 (8377d70b)
result: rebased, 3 commits (02881504, 67803572, 005bc13e), messages unchanged, tree clean, nothing pushed
gate: `npx tsc --noEmit` exit 0; `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md` passed (at each of the 3 commits)
not run: `just check`, any test or walk, `just requirements-update` (brief: economical)
markers and duplicates: no conflict marker; no duplicated log heading or changelog line
open: none

## Commit 1 (fix)
- CHANGELOG.md, Unreleased: both kept, the five CR-710 lines above those of CR-707, 705 and 704.

## Commit 2 (test)
- .github/workflows/ci.yml, `acceptance` matrix: the stack's 13 groups plus `myst` between `gfm` and `diagrams` (e2eGroups.ts order). Time limits are the stack's (job 5, step 4); `myst` took 97 s and 55 s in run 52189800891.
- docs/how-we-test.md: the stack's paragraphs, the `myst` one before `diagrams`, `myst` in the list.
- requirements/guidelines/project.guidelines.md: `myst` added to the stack's list of shards.
- package.json `test:breakout` and test/build/test_workflows.py: the stack's list plus `figureSizesInChromium`.
- test/core/render/mystFeatures.test.ts: CR-710's removal of the MYST-009#S3 marker and CR-708's PREVIEW-002#S7 marker.
- test/walks/bench.ts, interface and return: the stack's `openPreview`/`reopen`, plus `saveFile`. It stays beside `changeFile`: only `saveFile` tells the session of a `conf.py`.
- test/walks/bench.ts, `documentChanges`: one definition, the stack's (applied edits of the shown document). CR-710 counted every change event of the opened file; myst.test.ts asserts 1 after a rename (not run).
- test/walks/bench.ts, shutdown: `manager.diagnostics.stop()`, then the stack's wait for every page. `diagnostics.start()` (merged by git) now applies to every area's walk.

## requirements/tiers/log.md (merged by git, wrong spacing: fixed inside commits 2 and 3)
- Commit 2: the blank line before the CR-710 heading under 2026-12-27 restored.
- Commit 3: its entry had landed at the end of 2026-12-28 with no blank line; moved to the top of that date.
- Method: `git rebase -i` with a sequence editor marking the two commits `edit`, then `git add` and `--continue`.

## Earlier rebase on origin/main (1b846272)
ec4f6295 and c85abb2a; `just check` and `npm run test:walks` (46 pass) passed then, on the old base only.
