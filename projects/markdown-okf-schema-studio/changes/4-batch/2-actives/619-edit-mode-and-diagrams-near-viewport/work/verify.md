# Verify CR-619

Head: 302f26ba676521a26bda5bedfc696fd8d157b665

Scope: the Coordinator of Staff decided no perf-campaign and no speed or memory claim; the PR body figures are unverified by design and not judged here (full pass, no description judgment). Base for before: cb459a03 (merge-base of the branch; origin/main).

## 0. Delta after the restack, 4b7f927 -> 302f26b (judged at 302f26b)
Interdiff: git range-diff cb459a03..4b7f9274 97045517..302f26ba (97045517 is the new base, head of CR-630, an ancestor of HEAD).
Command: diff <(git diff cb459a03 4b7f9274 -- src test) <(git diff 9704551 HEAD -- src test): the only differing lines are two index hashes and one unchanged context line (a marker the base renamed to EDIT-136); no added or removed line of src/ or test/ differs. So the code and tests judged in 1-4 are the same change. PASS.
Requirements and CHANGELOG: the net diff differs only where the base rewrote the texts: EDIT-020 description and normative text reworded to the new style ("Markdown OKF Studio SHALL give the insert point of every body block near the viewport, and of every block once the first Tab has built them, ..."), its index line and the log entry placement (commit 302f26ba adds the missing blank line and fixes the EDIT-020 index line). SwRS 138, 139, 140 exist, StRS-EDIT-007 lists them, the markers in src and test cite 138, 139, 140 only (git diff 9704551 HEAD -- src test | grep req markers). PASS.
CI at 302f26b (gh pr checks 722, run 49966865891): static pass 8m20s, static-windows pass 7m54s, security pass, embed pass, viewer-graph pass, visual pass, visual-2 pass, visual-3 pass, visual-4 pass 13m37s (the round-4 target, table handles of fixture 63-breakout-table-handles). acceptance, integration, perf, stress skipped on a PR (heavy run is on demand): the heavy run at 4b7f927 (49952365696, green) is carried: the src/test diff is identical, and the base only changed requirement texts and comment markers. I did not run the test suite or just check (owned by CI, which passed). No long gate in chantier.yaml; the gate lines of handoff are the Driver's.

Wording check of the added requirement texts (informational: the project says "the warnings are advisory for now", project.guidelines.md line 280): `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements` at head lists 4 warnings of this CR in the scope editing, which the base left at none: EDIT-020 description-length 61 words (at most 60); EDIT-138 description-length 83 words; EDIT-139 title-length 78 characters (at most 70); EDIT-140 title-length 80 characters. Exit code 0 and `just requirements-lint` (job static) passes. Not a failed claim: left to the Driver or the owner.

## 1. Cost follows the view (carried from 4b7f927: src/ and test/ net diff identical, see 0)
Command (worktree head, after `npm run compile`):
`node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/page/editHandlesNearViewportInChromium.test.js`
Output at head: 5 tests, 5 pass, 0 fail (verifier/evidence/test-head-4b7f927.log).
Same file, with its helpers (editHandlesDocument.ts, editHandlesTabOrder.ts) copied into a detached checkout of the base cb459a03, same command: 3 pass, 2 FAIL:
- "the elements a toggle and a block open touch do not grow...": `toggle: 1834 against 7257 elements`, `open: 502 against 1998 elements`, `open: 6936 against 27506 mapped block reads` (63 vs 250 groups = 252 vs 1000 blocks).
- "a Tab inside an open block editor builds no handle, a Tab on the page builds the rest": `assert.ok(await bars() > near)` falsy on the base (all built at once there).
So the counter test is red before, green after: the touched elements and page-wide block reads no longer grow with the document (within 10 %). PASS.

## 2. Tab order unchanged, first Tab builds the rest (carried from 4b7f927: src/ and test/ net diff identical, see 0)
"the Tab list of the page in edit mode is the one of a page that built every handle at once": green at head, and green on base (the recorded list is the one of the old code, so the same list on both). The Tab-builds-the-rest test is red on base, green at head (claim 1). PASS.

## 3. Edit mode off (carried from 4b7f927: src/ and test/ net diff identical, see 0)
"with edit mode off no handle is visible, focusable or exported": green at head (no visible handle, none in the Tab list, exported HTML main holds none of the handle markers). Green on base too: the behaviour is kept. PASS.

## 4. Round-4 fix, breakout table column handles (carried from 4b7f927 for the local run; CI re-judged at 302f26b)
CI at 6eafad8 failed visual-4 with `63-breakout-table-handles--light--sticky-3--default.html: table move: the column handles are off their columns ... {'centre': 0.21, 'above': -1.77}` (work/visual4.log).
At head, `gh pr checks 722`: visual-4 pass (15m42s), visual, visual-2, visual-3 pass, run 49952336750.
Local: `npm run visual:render` then `uv run --no-sync --group docs python test/visual/capture.py --group table-editing` at head: exit 0, `{"status": "passed", "scenario_count": 34, "screenshot_count": 33}`; `table-editing/v26-handles-breakout-table-auto-light-900` and `v27-row-move-breakout-table-auto-light-900` (fixture 63-breakout-table-handles, the one with tableMoveChecks) passed, run-manifest.partial.json status passed, failureCount 0 (verifier/evidence/visual-table-editing-4b7f927.log). I did not capture the exact "sticky-3" page name separately; the proof is the CI visual-4 pass at this head plus this local group. PASS. No image opened or kept for the PR: none judged by look.

## 5. Requirements and markers (4b7f927, re-judged at 302f26b below in 0b)
EDIT-138, 139, 140 exist in requirements/tiers/swrs/editing and its index; EDIT-020 and StRS EDIT-007 updated. Markers: handleZone.ts implements 138, mappedBlocks.ts implements 139, exportContent.ts implements 140; the test file tests_req 138#S1,#S2, 139#S1,#S2, 140#S1. The ids are 138..140 (134..137 belong to other branches, see notes). `gh pr checks 722`: static pass, static-windows pass (after one re-run, pytest xdist crash, unrelated), security pass, embed pass. Driver note: `before first push at 4b7f927: just check: pass`. Heavy run 49952365696 green after one integration (1) re-run (VS Code download timeout), per notes. I did not run just check-markers / requirements-lint myself: owned by CI static, which passed. PASS.

## Not claimed
No speed, memory or ms figure (CoS decision). Spec step 7.2's campaign margins and step 6 are not judged.

## Wording
none judged (description not judged in a full pass). Note: CHANGELOG line ends with "(CR-619)" while sibling lines cite a PR number.

Cleanup: no base checkout made in this pass; my CI-wait background task was stopped; no probe app; no image captured or kept.
