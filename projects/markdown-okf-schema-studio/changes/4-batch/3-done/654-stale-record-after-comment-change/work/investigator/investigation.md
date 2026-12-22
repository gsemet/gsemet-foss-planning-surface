# CR-654 investigation (round 0)

- Smallest change: none in `src/` until a sequence fails. Add one real-window integration test (new file, step registered in 3 places) that plays sequences 1-4 and compares line attributes with a freshly loaded preview; add a `path: "full"` case to `commentThenEditInChromium.test.ts`. If a sequence is red, fix `followThreadChange` / `contentMorphThreadChange.ts` (spec 4.3).
- Base already holds CR-633 (`blankLines.untouchedBy`/`numberedFor` and `ContentDelta` exist at `e4516b2a` = origin/main): the reproduction runs on the right head.
- Whole-content path is reachable by plain text edits, no trick needed (section 2, simulated): see "Path table".
- Delta path is reached by the CR-632 shape (create, then revert + one edit): prefix 0, suffix 1, middle = nearly the whole document, so every block below the comment is paired by key and `moved`.
- Risks: (1) compare more than `data-line` (page-made `data-okf-list-item-line`, `data-sphinx-insert-after-line` are not in the records); (2) the host-side "previous" is the thread-adjusted old cut, not a re-cut: the path depends on it; (3) the worktree has no `node_modules` (`just dev` first); (4) the integration test cannot run in default CI, only heavy.
- Questions for the user: open: none

## Files and entry points

Page side (line numbers at `e4516b2a`):
- `src/page/modules/contentMorph.ts`: `Recorded` (165), `describe` (329), `record` (355), `followThreadChange` (366), `replace` (409, whole content path, `moved`/`copyPositions` at 431-432), `applyDelta` (452, `moved` 507-508, suffix shift 551-563), `copyPositions` (208, refuses a write, so rebuilds, when the page signature differs from the record), `shiftRecordedPosition` (250).
- `src/page/modules/contentMorphThreadChange.ts` (26 lines): `renumberedPosition` (regex of 16 line attributes), `renumberedSource`.
- `src/page/features/threadChange.ts`: `renumber` (252, uses `LINE_BEARING_SELECTOR` from `core/comments/threadChangeLines.ts`), `applyThreadChange` (316): renumber (336), markers, `followThreadChange` (361), edit mode: `handleZone.build(true)` and `blankLines.refresh()` with no change (373-374).
- `src/page/features/contentPatch.ts` 98-131: delta first, `replace` when the delta does not match (contentHtml non-empty) or when the host sent no delta.
- `src/page/features/blankLines.ts`: blank-line blocks carry no line attribute; their record is the `runs` map (`Run.line`). After a thread change `refresh()` has no change, so `untouchedBy(undefined, ..)` is false and the full placement reads the host's list again (new numbers). After a delta `untouchedBy` renumbers `runs` in place for the runs from the first kept block after the change (`numberedFor` guards a double shift).
Host side:
- `src/session/features/rendering.ts` 336-343: delta planned first (`planContentPatchDelta`, `src/core/preview/contentPatchDelta.ts`), else a whole plan; `contentHtml: ""` with a delta.
- `src/session/features/threadChanges.ts` `applied`/`recordAfter` (258-290): the host's chunk record follows the thread change (same update applied to the old chunks, no re-cut), so the next edit is planned between those chunks and the new text's cuts.
- `src/core/render/incrementalRender.ts` `splitIntoRenderChunks`: 16,384 chars minimum, heading cut at 60 lines, size cut at 180.

Attribute parity checked by reading: record regex (16 names) = `LINE_ATTRIBUTES` (18) minus the two page-made ones; both renumber through `renumberLine(value, lineMap, name)`. No gap found by reading; the spec expects "not reproduced".

## Path table (sequence, simulated, not yet run in the Studio)

Method: inline `node -e` on the compiled `out/` of the main clone (same commit `e4516b2a`), `splitIntoRenderChunks` on `documentOf(sections(120))` (960 lines, 15 chunks of 64 lines), a thread block of 5 lines + 1 blank inserted after "Body paragraph 30" (this moves later cuts by 2 lines: 254, 318, ...), the host record modelled as old cuts + thread text in chunk 3 + later `startLine` +6, then prefix/suffix as `planContentPatchDelta` does, with chunk equality taken on source text and startLine (an approximation: the real key is the sanitised html). To be confirmed in the Studio with the in-frame listener below.
- S1 create, then revert + edit para 3 + para 110 (the CR-632 case): delta, prefix 0, suffix 1, suffixLineDelta -6.
- S1d create, then Undo (text = TEXT): delta, prefix 3, suffix 11, lineDelta -6. Natural way to "bring the blocks back".
- S2 create, then revert + edit para 3 + para 118 (first and last chunk): WHOLE. Also WHOLE for 1, 2, 3, 5 paragraphs typed at the top of section 1 with the thread kept (the `known issue` of WORK-015, here the cuts move). Prefer the first: it brings the blocks back to their former lines and takes the whole path.
- S3 delete (record back to TEXT cuts), then re-add the block and edit para 3 + para 110: WHOLE; re-add only (or + para 110): delta, prefix 3, suffix 0. Natural way: delete, then Undo.
- S4: S1 and S3 with edit mode on.
Spec note: "lines added in the first section without a heading" works, but a first-and-last-chunk edit is simpler and keeps the revert shape.

## Risks

- Value derived from a size or number: none changed. The records mirror: `SOURCE_POSITION_ATTRIBUTES` (contentMorph.ts 56), `POSITION_LINE` (contentMorphThreadChange.ts 10), `LINE_ATTRIBUTES` (threadChangeLines.ts 12), `SHIFT_POSITION_ATTR_IN_SIG` (contentMorph.ts 247), `LINE_SHIFT_ATTRIBUTES` (242). A defect hunt that finds a new attribute must change all of them; `okf-frontmatter-end-line` is deliberately absent from the two shift lists (frontmatter sits above any thread).
- The page-made attributes `data-okf-list-item-line` and `data-sphinx-insert-after-line` are renumbered by the page after a thread change but are not in any record; `copyPositions` does not write them on a moved kept block. A fresh-load comparison must include them (compare every attribute whose name contains `line` or `block`, plus tab/radio `id`s), or a wrong list item line or bar would pass.
- Blank-line blocks and bars: compare class + position in the children order + the line the page holds for them (bars: `data-sphinx-insert-after-line`; blank-line blocks have no attribute, so compare their count and place among the children; their line is only in `runs`, readable by opening one, optional).
- The hook `getActivePreviewForTests().contentPatches` counts both paths; it cannot tell delta from whole. Use an in-frame `message` listener (as `recordMessages` in commentThenEditInChromium.test.ts), installed after the frame is ready and kept alive (no new document: a `window.__alive` flag). That a real VS Code webview inner frame receives the host's `message` events is expected (the page runtime listens the same way) but not yet run. Fallback: add nothing to `src/`; replicate the plan host-side in the test with `splitIntoRenderChunks`.
- Assert `threadChangeFallbacks` unchanged (0) after each comment action: a refused thread change falls back to a full document load and the sequence would not test the in-place path.
- File size: `commentThenEditInChromium.test.ts` 167 lines, `consecutiveComments.test.ts` 330: no ratchet problem either way. `commentAnchors.test.ts` is about a comments file (sidecar), not in-document threads: a file of its own is the better home.
- Registration for a new integration file (the spec says "listed in e2eGroups"): also `test/integration/trusted-suite.ts` (import, `STEP_RUNNERS` entry near line 271, and `scenarioSteps` for a solo run: `["setup", name]` like `consecutive-comments`) and `test/shared/trustedParts.ts` (`TRUSTED_PART_STEPS["1"]`); then `test/shared/e2eGroups.ts` `INTEGRATION_TESTS` row (group `review-annotations`). Adding the sequences to `consecutiveComments.test.ts` instead needs only its `locks` row changed, but mixes two subjects.
- Requirements: `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S16`; widen the second row of S16 (requirements/tiers/swrs/workspace/SwRS-MDOKFSTUDIO-WORK-015.md, line ~225) with the whole path, deletion and edit mode if the tests prove them; `just requirements-update`; Verification notes of that file already cite the Chromium test (line ~245), add the new file there.

## Questions for the user

None.

## Evidence plan

Kind of change: test-only (expected) or bug fix (if red); nothing visible to a reader. PR Impacts line: "No visual change" with the reason (pull-request.guidelines.md, Impacts); the project has no screenshot rule that applies; evidence is text in `evidence/`.

How to reproduce in the harness (`test/integration/`, a real VS Code window, `connectWorkbench()` gives the Playwright `Page` over CDP; `withCurrentFrame` gives the webview frame; `STUDIO_CDP_PORT` comes from the trusted suite):
1. Document: `documentOf(sections(120))` from `test/core/render/incrementalCorpus.ts` written to a fixture file (`createFixture` or `fs.mkdtempSync` under `test/integration/fixtures/`, as `consecutiveComments.test.ts` does); `openSidePreview` (or `openStudioEditor` for the custom editor) then `waitForRender`.
2. Comment: `sendPreviewMessageForTests({ type: "previewCommentCreate", selection, body, documentId, revision, requestId })` as `act()` does in `consecutiveComments.test.ts` (it reuses `selectionOf` on "Body paragraph 30 with ..."); delete with `previewCommentDelete`. These go through the real host, which sends `previewThreadChange` to the real page; check `getActivePreviewForTests().threadChangeFallbacks` stays 0.
3. Edit: `vscode.workspace.applyEdit` replacing the whole buffer with the wanted text (as the sequences name them), then `waitForRender`. For Undo variants use `vscode.commands.executeCommand("undo")` on the editor (as `tableCommentUndo.ts` does).
4. Path: before the edit, `frame.evaluate` installs a `message` listener pushing `delta`/`full` for `previewContentPatch`; read the last entry after the render; assert the expected path per sequence and that `__alive` still holds.
5. Fresh comparison: read a `lineStateOf(frame)` (every child of `#sphinx-myst-preview-content`: tag, class, every attribute whose name matches `line|block` or is an `id` of tab/radio) from the patched page; then `disposeActivePreviewForTests()` and reopen the same document (its buffer is unsaved and dirty snapshots render, see `dirtySnapshots.test.ts`) and read the same function; assert equality with a message naming the first block that differs. `stateOf`/`differenceOf` of `test/page/editEqualityCorpus.ts` can be reused for the whole content instead, but it reports less precisely and adds focus and hover noise in a real window.
6. Edit mode (S4): `setEditMode(page, true)` before the comment; the fixture adds two consecutive blank lines below the commented passage so the host lists a blank run (`data-okf-blank-runs`) and bars exist.
7. Optional last step: a real block edit below the comment (click, type, commit) to show the write goes to the right line (what the goal says); heavier, only if time allows.
Chromium pin (default CI, `commentThenEditInChromium.test.ts`): widen `path?: "delta"` to `"delta" | "full"`, add a case with S2 (first and last chunk edit) fixed `path: "full"`, and one deletion case (create, delete, then the S3 edit). `seenBy`'s `data.delta !== undefined ? "delta" : "full"` already tells the two.
Before/after for the deliberate defect (spec 6.2): make `followThreadChange` leave `recorded.position` as it was (comment out line 379); expect the integration test and the Chromium cases red, outputs in `evidence/`, defect not committed.
Running: `just dev` in the worktree first (no `node_modules` there; I did not run it, my card is read-only). `npm run test:integration` compiles, bundles and starts a VS Code window; on this Windows host it needs `STUDIO_VSCODE_EXECUTABLE` (a `Code.exe`) or a download, and an unlocked screen; `just preflight` skips the integration stage on Windows, so the integration proof for the final head is `gh workflow run ci.yml --ref <branch> -f heavy=true`. A solo local run: `STUDIO_REAL_INPUT_SCENARIO=<step name>` after adding the name to `scenarioSteps`. Unverified: that this Windows host can run the window.
Cannot be shown: the path the real Studio takes for a user's own edit beyond the sequences played (the chunk cuts depend on the text); and the Studio's own page parse counters (already covered by `editCostInChromium`).
