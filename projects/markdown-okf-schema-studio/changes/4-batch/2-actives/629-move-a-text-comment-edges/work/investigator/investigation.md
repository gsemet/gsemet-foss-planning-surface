# CR-629 investigation: drag the edges of a text comment

Smallest change: a new page module `textRetarget.ts` (hover/focus grips, in-block limits, one drag) sharing the grip/drag plumbing of `codeRetarget.ts`; the posted `retarget: "text"` value and a `{kind:"text", selection}` retarget message; a new host planner that removes the two markers and re-places them with the `planNewThread` placement rules; a `classifyRetargetMove` rule so the move needs no full render.
Q1: none blocking. Questions for the user: none.
Risk R1 (ids): the spec's ids are pre-CR-620; mapping is in `requirements/id-mapping-2026-12.csv`: 243->063, 244->064, 257->076, 228->048, 226->046, 241->061, 242->062, 230->050, 218->038, 086->018, TRUST-098->EMBED-021 (named move, check scope).
Risk R2 (order): the worktree is at origin/main `3968e8c4`; CR-617 in-place work is partly there, but CR-619/624/630-634 are not merged; `commentCompose.ts`, `inFilePlacement.ts`, `threadOnlyChange.ts` must be re-read on the final base before coding.
Risk R3 (size): `comments.ts` 772/800 lines, `commentThreads.ts` 707, `codeRetarget.ts` 483: new logic goes in new files; sharing code means extracting from `codeRetarget.ts` without weakening its tests.
Risk R4 (hard part): a move must keep the page equal for both marker elements; `classifyThreadChange` takes retarget edits only inside the thread block, and `classifyCreate` insertions only: a third rule with removals and additions is the largest new piece.
open: none

## Files and entry points

Page (`src/page/modules/`)
- `codeRetarget.ts`: model to share: `GRIP` attribute, `putGrip`, `draggedPassage` (code only), `installCodeRetarget` (`moved`, `drag`, `pending`, `refused`, 15 s `ANSWER_TIMEOUT_MS`, `alert`, `result`, `cancelDrag`, DRAGGING flag, `swallow` after a release). Its `pointerdown` handler already stops presses on `[data-okf-comment-grip]`; it also paints grips only for `retarget === "codeBlock"`, so a text grip must not go through `paintGrips`.
- `commentThreads.ts` (wires `installCodeRetarget` l.153, `retarget.shown` l.172, `alert` l.253, `pending` l.221, Escape l.592, `result` l.652): add the text module next to it; the refusal table of "On release" (S2/S12) lives here (popover open/replace logic, typed reply, REVIEW-038 discard question).
- `commentThreadData.ts` l.51, l.134: add `"text"` to `RETARGETS`; `codeRetarget.offer` (l.196) offers Set target for any `thread.retarget`: must exclude `"text"`.
- `commentPlan.ts` / `commentPlacements.ts`: highlight is `between` the marker elements; add a dragged-range override taking text first (as `retarget.dragged()` does for code, `placements.update(threads, dragged, change)`).
- `commentCompose.ts`: `selectionOf` / `CommentSelection` to export for the new passage; no second description.
- `src/page/features/studioMode.ts` (`previewMode`), `readonlyControls.ts`: text grips absent in read-only, not in `WRITE_CONTROL_SELECTORS`; running drag cancelled on the mode change.
- `src/page/runtime.ts` l.218: `retarget` hook posts `previewCommentRetarget`; type widen.
- `src/core/preview/styles/reviewCommentStyles.ts`: grip rules apply outside code.

Protocol: `src/core/protocol/hostToPage.ts` l.321 and `commentThreadData.ts` (retarget union), `pageToHostMessages.ts` l.433-435 (`target: CodeTarget | ImageRetarget` + text), `pageToHost.ts` l.407 (validator: reuse the creation selection check), `src/session/modeGate.ts` l.77 (already `reading-write`).

Host
- `src/core/comments/inFileSource.ts` `findRetargetable` (l.274): requires `ownLine` markers; gives `"content"` or code values. Needs a text case (markers inside a block, or on own lines around one paragraph/heading; `ownLine` fails for inline markers so inline threads are skipped today).
- `src/session/features/documentComments.ts`: `postedDocumentThreads` l.111 (drops `"content"` without target: must post `"text"`), `planCodeRetarget` l.145 (model), `editDocument` l.179, `applyWrittenEdits` (calls the store even for no change: add the `ok:true`, no call, no undo step rule).
- `src/session/features/comments.ts` `handleRetarget` l.758: third branch (file near the limit).
- New planner in `src/core/comments/` (e.g. `inFileRetargetText.ts`): remove both markers (like `planDelete` l.314 of `inFileThreads.ts`, incl. emptied marker lines), then `planNewThread` placement (`inFilePlacement.ts` l.514) with `{kind:"range"}`; reuse `inFileMove.ts planJsonMove` as the pattern of "re-place an existing thread through planNewThread". Needs `planNewThread` split: placing markers vs writing the thread block (`planCreate`, l.607); for a move the both-marker-elements-on-page check must always run (l.627-631 only runs for image targets or media); the whole-block fallback (`wholeBlock`, `attempts`) must be refused unless the passage is the whole block; `onlyPassage` for stale revisions.
- No-render path: `threadOnlyChange.ts` l.305 (`retarget` -> `insideBlockOnly`), `threadCreateChange.ts` (insertions only), `threadChangeUpdate.ts` (`remove`/`add` already exist), `src/page/features/threadChange.ts` applies both.

Tests to touch: `test/session/retargetComments.test.ts:124` (two rows, "a text thread" and "no target on prose", expect `"text"`; rename title); `test/session/threadChangeSession.test.ts`, `test/page/threadChangeInChromium.test.ts`, `test/page/modules/codeRetarget.test.ts` (stay green), `test/page/studioMode.test.ts`, `test/core/protocol/pageToHost.test.ts`, `test/session/modeGate.test.ts`, real window `test/integration/realInput/codeRetarget.ts` (`scenarioCommentRetarget`, registered `run.ts` l.75/268/353, plus `test/shared/realInputNames.ts`). Docs: `docs/user/review-comments.md`, `.agents/glossary/common.md`, `CHANGELOG.md`.

## Risks (values other code measures from)
- `retarget` union `"codeBlock"|"innerCodeBlock"|"content"` is written in 4 places (hostToPage l.321, commentThreadData l.51, inFileThreads l.82, inFileSource l.289) plus the predicate `thread.retarget` truthiness in `codeRetarget.ts` l.178/196 and `documentComments.ts` l.111/150: every truthiness test would treat `"text"` as a code retarget. `planCodeRetarget` l.150 must refuse `"text"` for a code target (kept row "text thread" in the refusal test).
- `ANSWER_TIMEOUT_MS = 15000` is duplicated by design; share it, do not copy (and the `data-okf-grip-dragging` flag).
- File limits: constitution file-size check on `comments.ts` (772/800) and `commentThreads.ts`; `just check` has a file-size step.
- `editableThread` / `readThreadSource` returns a thread whose markers are not yet classified "in one text block": the host needs a new test of "one block with a visible character" on the parsed tree; placement is on the page side (page does not know source), so the host check is authoritative.
- A caret over zero-width, images, BMP pairs: page-side limits are visible-character based (Q6); rendered text of the edge must equal what `edgeOffset` re-finds (`renderedCharacters`), otherwise a drag lands off by one.
- Hover grips must not alter text content, layout or focus (copy/export): reuse the `data-okf-comment-grip` attribute (already stripped by export and copy), absolutely positioned, never splitting text nodes as `putGrip` does (it cuts text nodes; that changes `normalize`/selection; prefer inserting between nodes or an overlay).

## Questions only the user can answer
None. (Spec Q1-Q8 and S1-S12 are settled in `02-answers.md`.)

## Evidence plan
Kind: user-visible interaction change (page behaviour + document write). Before/after: the spec's evidence table (rows 1-17) is the plan; the project's own rules (screenshot guideline of the visual tests, `just ci-visual`) rank above. Techniques: page unit tests (jsdom) for grips/limits/refusals; core and session tests comparing the whole source and the rendered page; Chromium equality tests for in-place vs full render; one real-window input scenario (hover, drag the end grip, one undo restores) via `test/integration/realInput`; visual scenarios light and dark of a thread with grips in a paragraph and a cell (existing reference images unchanged). Before = grips absent, retarget posted `undefined` (the two changed assertions fail on the old code); after = grips and moved markers. Cannot be shown: the 15 s timeout in a real window (shown in page test with fake timers); a keyboard/touch move (out of scope). Screenshots must hide the username and home folder.
