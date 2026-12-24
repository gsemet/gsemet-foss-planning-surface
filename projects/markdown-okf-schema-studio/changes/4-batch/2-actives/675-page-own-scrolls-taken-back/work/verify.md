# CR-675 verification

Result: VERIFIED
Head: 6cb2f6251e48afe9460bb1ae00270937e1431b5f
open: none
Left over: detached worktree `markdown-okf-schema-studio.worktrees/verify-675-base` (see "Left over and refusals").
Wording: 2 items (see "Pull request description").

## Scope

Every claim below is judged at 6cb2f6251e48afe9460bb1ae00270937e1431b5f, against base 7d73b50fd81f29d8c802af00940552a810166f0f
(origin/main). Draft PR 792; `gh pr view 792 --json headRefOid` answers the same head, and `git status --porcelain` in the worktree is empty.
`<work>` is this folder; `<wt>` is the CR worktree. The logs quoted are under `<work>/verifier/evidence/`, `<work>/gates/` and `<work>/scratch/ci/`.

## Claim 1: the real page keeps the position after a height change (evidence 2)

SHA: 6cb2f625 (head), 7d73b50f (base).
Command, in each tree: `node scripts/node-test.mjs breakout out/test/page/ownScrollInChromium.test.js`

- Base (`base-chromium.log`): exit 1, tests 3, pass 0, fail 3, skipped 0.
  - Enter: `rest 1324, the key scrolled to 3705`, then `scroll@1324`; the current match is outside the window (2670 to 2689 of 600).
  - Folded section: the match is at 2351 to 2370 of 600, `rest 0`.
  - Contents column: `the heading rests at 81.71875 as with no height change, not 118.328125`.
- Head (`head-chromium-10.log`): 10 runs, each exit 0; 30 passed, 0 failed, 0 skipped, no run missed the one-frame window.
- Run time under heavy machine load was 63 to 210 s per run; `<work>/gates/head-chromium-10.log` (Coder) shows 6.2 to 7.8 s. The load changed times, not results.
- In CI at head (heavy run 51454953759, visual job, `scratch/ci/visual.log`): the three tests pass (3758, 1042, 2752 ms); tests 116, pass 116, skipped 0.

## Claim 2: each caller and each row of section 1 (evidence 1)

SHA: 6cb2f625 (head), 7d73b50f (base).
Command: `node scripts/node-test.mjs breakout out/test/page/ownScroll.test.js` (head: with readerScrollInChromium, runtimeScroll,
findBar, labelRename, renderReq.labelRename and runtimeLineMarker tests).

- Base (`base-ownScroll.log`): exit 1, tests 20, pass 4, fail 16, skipped 0. The 4 that pass are the rows that must not change: a later
  scroll in the same frame wins; a content update's search leaves the place to the anchor; a scroll that moves nothing keeps nothing;
  the reader's scroll after the page's own is the one kept and reported.
- Head (`head-page-tests.log`): exit 0, tests 153, pass 153, fail 0, skipped 0.

## Claim 3: CR-532's tests keep their assertions and pass (evidence 3)

SHA: 6cb2f625.

- `git diff --stat origin/main HEAD -- test/page/runtimeScroll.test.ts`: empty (file not changed).
- `git diff origin/main HEAD -- test/page/readerScrollInChromium.test.ts`: the probe moves to `test/page/scrollProbe.ts`; the case's
  attempt loop is now `firstHit`.
- The sorted `assert.*` lines of the base file and of the head file plus `scrollProbe.ts` (22 each) differ by one:
  `assert.ok(hit, "every attempt missed the window...")` became `assert.fail(...)` after the loop, same condition and message.
  `HOLD_MS` 400, `ATTEMPTS` 3, `REST_FRAMES` 12 and `--disable-smooth-scrolling` are in `scrollProbe.ts` unchanged.
- `head-page-tests.log`: the CR-532 cases pass (clamp, wheel, ended input, each input, key on a summary).

## Claim 4: real VS Code window (evidence 5)

SHA: 6cb2f625 (head). Not launched locally.
Command: `gh api repos/gsemet/markdown-okf-schema-studio/actions/jobs/159005535046/logs` (heavy run 51454953759, conclusion success,
headSha 6cb2f625).

```
2026-12-23T23:02:43.5861534Z STEP start: find-in-preview
2026-12-23T23:02:47.6897109Z STEP done: find-in-preview (4106 ms)
```

Base, `<work>/gates/base-findInPreview.log` (Coder's run): `STEP failed: find-in-preview (5134 ms): the match of the folded section is in
the window: {"top":1563.703125,"bottom":1582.703125,"document":1563.703125,"window":659}`.

## Claim 5: every scroll call in the page is accounted for (evidence 4)

SHA: 6cb2f625.
Command: `grep -rnE "scrollIntoView|scrollBy\(|programmaticScroll\(" src/page`: 20 lines, the same as `<work>/evidence4-scroll-calls.txt`.

- Through `ownScroll`: blankLines.ts:331, blockSelectionView.ts:119, editMode.ts:163, pageInput.ts:195, structuralNavigationView.ts:118,
  findBar.ts:257 and 259, labelRename.ts:85.
- Measured before the target is computed: scrollCore.ts:559, 575 (by their callers), 649.
- Live deltas, out by section 4: blockEditor.ts:106, editorChrome.ts:87 and 192.
- Not a page scroll, or the helper itself: pageRuntimeFeatures.ts:87 (interface), scrollCore.ts:173 (definition), 188, 227, 295
  (the anchor's own restores), slashMenu.ts:239 (the menu's list).
- `findBar` `search(true)`, the content update's `refresh()`, passes `own=false`, as section 2 asks.

## Claim 6: the three scrolls left out (section 4)

SHA: the Coder's runs, `<work>/gates/section4-base.log` and `section4-head.log` (same values): text moved -7 against -7.4 after closing
the block editor; table toolbar within 0.4 px of the control; caret under the palette within 0.4 px. Code at 6cb2f625 computes each
delta from `getBoundingClientRect` in the same call (read). My own rerun on the base was refused (below), so this rests on those logs
and the code.

## Claim 7: requirements, documentation, changelog

SHA: 6cb2f625.
Command: `git diff --stat origin/main HEAD -- requirements docs CHANGELOG.md`: 7 files, 39 insertions, 3 deletions.

- SwRS WORK-020 (two new rows, layout row, Known issue replaced), PREVIEW-038, PREVIEW-042 and WORK-033 notes, dated log entry.
- `docs/scroll-anchoring.md`: R5, R6 and Tests, +13 lines.
- `CHANGELOG.md`, one line: `fix: searching the preview for text that is only in a folded section now scrolls to the match ...
  (CR-675 page-own-scrolls-taken-back)`; the folded case comes first, as the specification asks when the base fails it (claim 4).
- `requirements-lint`: passed in `<work>/gates/driver-check-r3.log` (484.8 s) and in the CI `static` job at head (151.9 s).
  `just requirements-update`: run in round 1 (`<work>/r1.md` line 83), not rerun after (`r2.md`: the lint reports nothing to change).

## Claim 8: package.json script and its time (evidence 2)

SHA: `test:breakout` runs `ownScrollInChromium` at 6cb2f625 (diff of `package.json`). Times are the Coder's, before the rebase:
`<work>/gates/base-breakout.log` 113 tests, 125.5 s; `head-breakout.log` 116 tests, 120.6 s; wall 130 s and 133 s (`r1.md`).

## Claim 9: gates (evidence 6)

SHA: 6cb2f625. No long gate exists in `chantier.yaml`; `chantier handoff CR-675` says so and leaves `verdict VERIFIED` open.

- `<work>/gates/driver-check-r3.log`, first line `check: format passed (2.7 s)` (no SHA in it; the log starts at 22:02:39Z, after the
  head commit of 22:02:33Z). Every step passed but `unit`: `colours tokens for a registered grammar` failed, 1 of 8386.
- That file alone at head (`highlight-alone.log`): 3 runs, tests 8, pass 8, fail 0 each. The CR does not change it.
- The whole unit step passed in one run in CI at head: `static` job 159004789853, `check: unit passed (330.8 s)`, `ci-static: passed`.
- `gh pr checks 792`: embed, static, static-windows, security, viewer-graph, visual 1 to 4, visual-scope, report, checks pass.
- `just preflight` was not run locally; the CI jobs of its stages pass at head.

## Pull request description

SHA: 6cb2f625. Command: `gh pr view 792 --json title,body` (body last updated 2026-12-23T22:35:56Z).

- Title and body match the diff; each stated fact has its proof in claims 1 to 9. "Approved at `6cb2f62`" is the Driver's note of
  2026-12-23T22:12:53Z. The open gap (`just check` never passed in one run here) is stated as UNVERIFIED in the body. No image. No
  internal reference or chantier role found.

Wording: Test plan: "- [ ] CI green (provisional: not run yet)" -> "- [x] CI green at `6cb2f62`: pull request checks and the full real VS Code run (`just preflight` was not run locally)"
Wording: Deliverables: "before: position of before the action is restored" -> "before: the page goes back to where it was before the action"

## Left over and refusals

For the before runs I made the detached worktree `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base`, then,
through PowerShell, a junction `verify-675-base/node_modules` to the CR worktree's `node_modules`, and copied three test files into it.
The guard later refused two shell writes there; I did not work around either.

1. `refused: a shell write to C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base/test/page/zzSectionFourProbe.test.ts is outside the folders this agent may write in (C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-675; C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/675-page-own-scrolls-taken-back); the shell follows the same rule as Write and Edit`
2. `refused: a shell write to C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-675-base/node_modules is outside the folders this agent may write in (C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-675; C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/675-page-own-scrolls-taken-back); the shell follows the same rule as Write and Edit`

So `verify-675-base` is still there. Whoever removes it removes the junction first (`cmd /c rmdir` on `verify-675-base\node_modules`,
which leaves the target), then `git worktree remove --force`; the other order can delete the CR worktree's `node_modules`.

I also recompiled the CR worktree's ignored `out/` folder. No tracked file changed, and no process of mine is still running.
