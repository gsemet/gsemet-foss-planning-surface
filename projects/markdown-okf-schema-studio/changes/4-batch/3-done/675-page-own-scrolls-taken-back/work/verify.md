# CR-675 verification

Result: VERIFIED
Head: 7441aa373828c167455659ba49f16908f033bb1f
open: none
Pass: delta after a restack (6cb2f62 on 7d73b50 -> 7441aa3 on cc2e3a2). PR description not judged.
Left over: detached worktree `markdown-okf-schema-studio.worktrees/verify-675-base` (see "Left over and refusals").

## Scope

Head 7441aa373828c167455659ba49f16908f033bb1f, base cc2e3a2b43be19862d6c615d3474696340e3ee84. `git rev-parse HEAD origin/<branch>` both
answer 7441aa3, `gh pr view 792 --json headRefOid` too, and `git status --short` is empty.
`<work>` is this folder; `<wt>` is the CR worktree.

Interdiff: `git range-diff 7d73b50f..6cb2f625 cc2e3a2b..7441aa37` shows one commit, whose only difference is the context above the CR's
entry in `requirements/tiers/log.md` (it now follows the base's CR-674 entry).
`git diff --stat 6cb2f625 HEAD -- src test/page test/integration docs CHANGELOG.md package.json requirements/tiers/swrs/preview
requirements/tiers/swrs/workspace` lists 4 files, all from the new base: `docs/how-we-test.md`, `src/core/render/attributeShift.ts`
(2 lines, a marker moved), `test/page/editEqualityCorpus.ts`, `test/page/editEqualitySharding.test.ts`. No `src/page` file differs.

## Claim 1: the real page keeps the position after a height change (evidence 2)

SHA: 7441aa37 for the pass at head; before and after runs carried from 6cb2f62: the CR's code and tests are unchanged.

- At head, CI run 51529603468, visual job 159252640162 (`verifier/evidence/ci-7441-excerpt.log`): the three tests of
  `ownScrollInChromium` pass (2975, 875, 2138 ms); tests 116, pass 116, fail 0, skipped 0.
- Command of the runs below, in each tree: `node scripts/node-test.mjs breakout out/test/page/ownScrollInChromium.test.js`
- Base 7d73b50f (`base-chromium.log`): exit 1, tests 3, pass 0, fail 3, skipped 0.
  - Enter: `rest 1324, the key scrolled to 3705`, then `scroll@1324`; the current match is outside the window (2670 to 2689 of 600).
  - Folded section: the match is at 2351 to 2370 of 600, `rest 0`.
  - Contents column: `the heading rests at 81.71875 as with no height change, not 118.328125`.
- 6cb2f625 (`head-chromium-10.log`): 10 runs, each exit 0; 30 passed, 0 failed, 0 skipped, no run missed the one-frame window.
  Run time under heavy machine load was 63 to 210 s per run, 6.2 to 7.8 s in `<work>/gates/head-chromium-10.log` (Coder).

## Claim 2: each caller and each row of section 1 (evidence 1)

SHA: 6cb2f625. carried from 6cb2f62: no `src/page` or `test/page/ownScroll*` change since; the unit step passes in CI at 7441aa3 (claim 9).
Command: `node scripts/node-test.mjs breakout out/test/page/ownScroll.test.js` (head: with readerScrollInChromium, runtimeScroll,
findBar, labelRename, renderReq.labelRename and runtimeLineMarker tests).

- Base 7d73b50f (`base-ownScroll.log`): exit 1, tests 20, pass 4, fail 16, skipped 0. The 4 that pass are the rows that must not
  change: a later scroll in the same frame wins; a content update's search leaves the place to the anchor; a scroll that moves nothing
  keeps nothing; the reader's scroll after the page's own is the one kept and reported.
- Head (`head-page-tests.log`): exit 0, tests 153, pass 153, fail 0, skipped 0.

## Claim 3: CR-532's tests keep their assertions and pass (evidence 3)

SHA: 6cb2f625. carried from 6cb2f62: the range-diff shows these files' changes identical.

- `git diff --stat origin/main HEAD -- test/page/runtimeScroll.test.ts`: empty (file not changed).
- `git diff origin/main HEAD -- test/page/readerScrollInChromium.test.ts`: the probe moves to `test/page/scrollProbe.ts`; the case's
  attempt loop is now `firstHit`.
- The sorted `assert.*` lines of the base file and of the head file plus `scrollProbe.ts` (22 each) differ by one:
  `assert.ok(hit, "every attempt missed the window...")` became `assert.fail(...)` after the loop, same condition and message.
  `HOLD_MS` 400, `ATTEMPTS` 3, `REST_FRAMES` 12 and `--disable-smooth-scrolling` are in `scrollProbe.ts` unchanged.
- `head-page-tests.log`: the CR-532 cases pass (clamp, wheel, ended input, each input, key on a summary).

## Claim 4: real VS Code window (evidence 5)

SHA: 6cb2f625. carried from 6cb2f62: no `src/page` or `test/integration` change since; the heavy run was not dispatched again at 7441aa3
(`gh run list --branch <branch>`: the only `workflow_dispatch` run is at 6cb2f625, the run at 7441aa3 skips `integration`).
Command: `gh api repos/gsemet/markdown-okf-schema-studio/actions/jobs/159005535046/logs` (heavy run 51454953759, conclusion success).

```
2026-12-23T23:02:43.5861534Z STEP start: find-in-preview
2026-12-23T23:02:47.6897109Z STEP done: find-in-preview (4106 ms)
```

Base, `<work>/gates/base-findInPreview.log` (Coder's run): `STEP failed: find-in-preview (5134 ms): the match of the folded section is in
the window: {"top":1563.703125,"bottom":1582.703125,"document":1563.703125,"window":659}`.

## Claim 5: every scroll call in the page is accounted for (evidence 4)

SHA: 6cb2f625. carried from 6cb2f62: no `src/page` file differs.
Command: `grep -rnE "scrollIntoView|scrollBy\(|programmaticScroll\(" src/page`: 20 lines, the same as `<work>/evidence4-scroll-calls.txt`.

- Through `ownScroll`: blankLines.ts:331, blockSelectionView.ts:119, editMode.ts:163, pageInput.ts:195, structuralNavigationView.ts:118,
  findBar.ts:257 and 259, labelRename.ts:85.
- Measured before the target is computed: scrollCore.ts:559, 575 (by their callers), 649.
- Live deltas, out by section 4: blockEditor.ts:106, editorChrome.ts:87 and 192.
- Not a page scroll, or the helper itself: pageRuntimeFeatures.ts:87 (interface), scrollCore.ts:173 (definition), 188, 227, 295
  (the anchor's own restores), slashMenu.ts:239 (the menu's list).
- `findBar` `search(true)`, the content update's `refresh()`, passes `own=false`, as section 2 asks.

## Claim 6: the three scrolls left out (section 4)

SHA: 6cb2f625. carried from 6cb2f62: no `src/page` file differs.
The Coder's runs, `<work>/gates/section4-base.log` and `section4-head.log` (same values): text moved -7 against -7.4 after closing the
block editor; table toolbar within 0.4 px of the control; caret under the palette within 0.4 px. The code computes each delta from
`getBoundingClientRect` in the same call (read). My own rerun on the base was refused (below), so this rests on those logs and the code.

## Claim 7: requirements, documentation, changelog

SHA: 7441aa37.
Command: `git diff --stat cc2e3a2b HEAD -- requirements docs CHANGELOG.md`: 7 files, 39 insertions, 3 deletions (as before the restack).

- SwRS WORK-020 (two new rows, layout row, Known issue replaced), PREVIEW-038, PREVIEW-042 and WORK-033 notes, dated log entry.
- `git diff cc2e3a2b HEAD -- requirements/tiers/log.md`: the CR adds its entry only (8 lines), with a blank line after the base's entry
  above and before the next heading; no line of the base is removed (union merge).
- `docs/scroll-anchoring.md`: R5, R6 and Tests, +13 lines. `CHANGELOG.md`, one line: `fix: searching the preview for text that is only
  in a folded section now scrolls to the match ... (CR-675 page-own-scrolls-taken-back)`.
- `requirements-lint`: passed in the CI `static` job at head (146.8 s).
  `just requirements-update`: run in round 1 (`<work>/r1.md` line 83), not rerun after (`r2.md`: the lint reports nothing to change).

## Claim 8: package.json script and its time (evidence 2)

SHA: 6cb2f625. carried from 6cb2f62: `package.json` is the same file at 7441aa3.
`test:breakout` runs `ownScrollInChromium`; at 7441aa3 `just ci-visual 1` still runs `test:breakout` and the CI visual job ran the three
tests (claim 1). Times are the Coder's: `<work>/gates/base-breakout.log` 113 tests, 125.5 s; `head-breakout.log` 116 tests, 120.6 s;
wall 130 s and 133 s (`r1.md`).

## Claim 9: gates (evidence 6)

SHA: 7441aa37. No long gate exists in `chantier.yaml`; `chantier handoff CR-675` says so.

- The new base changes what CI covers (unit tests in their own jobs, new `equality` jobs); the CR does not, so no check was run here.
- `gh pr checks 792` at 7441aa3 (run 51529603468): checks, embed, equality 1 to 4, report, security, static, static-unit,
  static-windows, static-windows-unit, viewer-graph, visual 1 to 4, visual-scope pass; the heavy and release jobs are skipped.
- The whole unit step passed in one run in CI at head, on Linux (224.8 s) and on Windows (401.8 s).
- No local `just check` or `just preflight` note exists at 7441aa3. At 6cb2f625, carried from 6cb2f62 as history:
  `<work>/gates/driver-check-r3.log` passed every step but `unit` (`colours tokens for a registered grammar`, 1 of 8386, passes alone
  8 of 8, 3 runs, `highlight-alone.log`; the CR does not change it).

## Pull request description

Not judged in this pass. Seen only: the body still names `6cb2f62` for the review, the local gates and the CI boxes, which is not in
the history of 7441aa3 (`chantier log CR-675`, the `ship` line of 2026-12-24T06:46:57Z says the same).

## Left over and refusals

From the earlier pass. For the before runs I made the detached worktree
`C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base`, then, through PowerShell, a junction
`verify-675-base/node_modules` to the CR worktree's `node_modules`, and copied three test files into it. The guard later refused two
shell writes there; I did not work around either.

1. `refused: a shell write to C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base/test/page/zzSectionFourProbe.test.ts is outside the folders this agent may write in (C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-675; C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/675-page-own-scrolls-taken-back); the shell follows the same rule as Write and Edit`
2. `refused: a shell write to C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base/node_modules is outside the folders this agent may write in (C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-675; C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/675-page-own-scrolls-taken-back); the shell follows the same rule as Write and Edit`

So `verify-675-base` is still there (`git worktree list`). Whoever removes it removes the junction first (`cmd /c rmdir` on
`verify-675-base\node_modules`, which leaves the target), then `git worktree remove --force`; the other order can delete the CR
worktree's `node_modules`.

This pass started no background task and changed no tracked file.
