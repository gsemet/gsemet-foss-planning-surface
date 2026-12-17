# Verify CR-619

Head: 4b7f9274a1dc891e8ac36cd06fdd82dc710fbf59

Scope: the Coordinator of Staff decided no perf-campaign and no speed or memory claim; the PR body figures are unverified by design and not judged here (full pass, no description judgment). Base for before: cb459a03 (merge-base of the branch; origin/main).

## 1. Cost follows the view (judged at 4b7f927)
Command (worktree head, after `npm run compile`):
`node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/page/editHandlesNearViewportInChromium.test.js`
Output at head: 5 tests, 5 pass, 0 fail (verifier/evidence/test-head-4b7f927.log).
Same file, with its helpers (editHandlesDocument.ts, editHandlesTabOrder.ts) copied into a detached checkout of the base cb459a03, same command: 3 pass, 2 FAIL:
- "the elements a toggle and a block open touch do not grow...": `toggle: 1834 against 7257 elements`, `open: 502 against 1998 elements`, `open: 6936 against 27506 mapped block reads` (63 vs 250 groups = 252 vs 1000 blocks).
- "a Tab inside an open block editor builds no handle, a Tab on the page builds the rest": `assert.ok(await bars() > near)` falsy on the base (all built at once there).
So the counter test is red before, green after: the touched elements and page-wide block reads no longer grow with the document (within 10 %). PASS.

## 2. Tab order unchanged, first Tab builds the rest (4b7f927)
"the Tab list of the page in edit mode is the one of a page that built every handle at once": green at head, and green on base (the recorded list is the one of the old code, so the same list on both). The Tab-builds-the-rest test is red on base, green at head (claim 1). PASS.

## 3. Edit mode off (4b7f927)
"with edit mode off no handle is visible, focusable or exported": green at head (no visible handle, none in the Tab list, exported HTML main holds none of the handle markers). Green on base too: the behaviour is kept. PASS.

## 4. Round-4 fix, breakout table column handles (4b7f927)
CI at 6eafad8 failed visual-4 with `63-breakout-table-handles--light--sticky-3--default.html: table move: the column handles are off their columns ... {'centre': 0.21, 'above': -1.77}` (work/visual4.log).
At head, `gh pr checks 722`: visual-4 pass (15m42s), visual, visual-2, visual-3 pass, run 49952336750.
Local: `npm run visual:render` then `uv run --no-sync --group docs python test/visual/capture.py --group table-editing` at head: exit 0, `{"status": "passed", "scenario_count": 34, "screenshot_count": 33}`; `table-editing/v26-handles-breakout-table-auto-light-900` and `v27-row-move-breakout-table-auto-light-900` (fixture 63-breakout-table-handles, the one with tableMoveChecks) passed, run-manifest.partial.json status passed, failureCount 0 (verifier/evidence/visual-table-editing-4b7f927.log). I did not capture the exact "sticky-3" page name separately; the proof is the CI visual-4 pass at this head plus this local group. PASS. No image opened or kept for the PR: none judged by look.

## 5. Requirements and markers (4b7f927)
EDIT-138, 139, 140 exist in requirements/tiers/swrs/editing and its index; EDIT-020 and StRS EDIT-007 updated. Markers: handleZone.ts implements 138, mappedBlocks.ts implements 139, exportContent.ts implements 140; the test file tests_req 138#S1,#S2, 139#S1,#S2, 140#S1. The ids are 138..140 (134..137 belong to other branches, see notes). `gh pr checks 722`: static pass, static-windows pass (after one re-run, pytest xdist crash, unrelated), security pass, embed pass. Driver note: `before first push at 4b7f927: just check: pass`. Heavy run 49952365696 green after one integration (1) re-run (VS Code download timeout), per notes. I did not run just check-markers / requirements-lint myself: owned by CI static, which passed. PASS.

## Not claimed
No speed, memory or ms figure (CoS decision). Spec step 7.2's campaign margins and step 6 are not judged.

## Wording
none judged (description not judged in a full pass). Note: CHANGELOG line ends with "(CR-619)" while sibling lines cite a PR number.

Cleanup: base checkout removed; no background task left; no image kept.
