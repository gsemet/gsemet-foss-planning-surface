# CR-753 investigation (base 9108e58b3, worktree clean, read only)
Smallest change: a pure core planner (label edit + thread targets), one request/result message pair with its own session handler file, one page module (double-click, field in an overlay) that does not depend on comments; one new SwRS, three amended.
StRS: none new or changed; the new SwRS derives from StRS-MDOKFSTUDIO-EDIT-009. Questions for the user: none (storyboard approval before the take is already a gate of the spec).
- R1 Double-click is eaten or lands elsewhere (listener order, popover, word selection)
- R2 The new module cannot lean on the pick, which is absent with comments turned off
- R3 A new render while the field is open would leave Enter refused for ever
- R4 A declaration line for a sequence participant: Mermaid ordering behaviour is unverified
- R5 `a & b --> c` arrows share one label span
- R6 Thread targets must be retargeted in the same edit
- R7 Tables, counts and the 800-line ratchet that a new message type touches
- R8 Requirements and tests that say a double-click does nothing
- R9 The clip gates the end: real window, low memory, maintainer approval

## Files and entry points
Paths are under `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-753`.

Core (`src/core`)
- New `comments/diagramTextEdit.ts`: (document text, block lines, DiagramTarget, new text) -> `TextEdit[]` or a refusal reason. It does the grammar quoting, the declaration line, the structure check with `readDiagram`, and the thread retargets.
- `comments/diagramPassage.ts`: reuse (export) the private `placedDiagrams`, `offsetOf` and `positionOf` (indent and quote marks, code-point columns, file diagrams skipped).
- `comments/{flowchart,sequence,class,state,er}Source.ts`: the listers give `text` positions, not the span of the label alone. Add that span. `elementSources.test.ts` compares a projection (`shown`), so a new field does not break it. Box ids and arrow names come from ids and ends, so relabelling keeps them.
- `comments/inFileSource.ts` (`readThreadSource`, `findElements`), `inFileFormat.ts` `planRetarget`, `targetPlans.ts`: thread retargeting. `edits/textEdit.ts`: non-overlapping edits, offsets in the original text.

Protocol and session
- `protocol/pageToHostMessages.ts`, `pageToHost.ts`, `hostToPage.ts`: `previewDiagramTextEdit` and `previewDiagramTextEditResult` (model: `previewCheckboxToggle`).
- `session/pageMessages.ts`: `PAGE_MESSAGE_GATES` and the `refuseRequest` case list. `session/modeGate.ts`: `reading-write`.
- New `session/features/diagramTextEdits.ts`, registered as `sourceEdits.ts` ~59-71: `currentPreviewDocument` (else STALE_REQUEST), `preview.edits.active` (else "Save or cancel..."), plan, then `applyWrittenEdits(..., { ownUndoStep: true })`. The spec says "through SourceEditController.apply"; that method is private and is exactly this one call. Do not go through `documentComments` (it refuses untitled documents).

Page (`src/page`)
- New `modules/diagramTextEdit.ts`, wired in `runtime.ts` whatever `commentsEnabled` says, and before `installCommentThreads` (~242).
- Reuse `createDiagramHits` (`diagramHit.ts`: `at`, `named`). Exclude `a.myst-diagram-file` and `data-sphinx-preview-included`. Offer nothing in edit mode or when the mode forbids reading writes.
- `diagramPick.ts`: add a public `drop()` and count the open field in its `busy`. `runtime.ts` `commentingBusy` must count it too (comment box, ~205-262), and the content-update restore (~266) needs the field's restore beside `diagramPick.restore`.
- `features/lineMarker.ts` `SOURCE_EDIT_TYPES`: add the request. `hostRequests` (~306) carries the round trip but is created after line 242: pass a callback or move it up.

Docs and requirements: `docs/user/mermaid.md` (new section and GIF), `docs/user/review-comments.md` ("Pick an element and comment it" links to it), new `docs/demo-video/clips/edit-mermaid-text/`. The writing skill is unchanged.

## Requirements
- Parent of the new SwRS: StRS-MDOKFSTUDIO-EDIT-009 "A writer's preview edits land exactly or are refused with a reason" (approved): exact lines, one undo step, line endings kept, or a readable refusal. It covers this edit as written. StRS-DIAG-001 (reads and inserts diagrams) does not cover editing a label.
- No StRS text is new or changed, so no owner approval and no new Main path or acceptance path.
- New SwRS: `okfreq new`, scope `editing` (project.guidelines.md: a product-area scope holds what the Studio does with a construct), `derives_from` EDIT-009, `--lifecycle proposed`, Behaviour scenarios each with a test. Possible `depends_on`: EDIT-013, EDIT-036, REVIEW-087, REVIEW-088, REVIEW-091.
- Amend SwRS WORK-019 (S10 and "the page registers no double-click listener"; already inaccurate, since `commentThreads.ts` and `imageRetarget.ts` register one), REVIEW-091, REVIEW-088 (S3: a thread is lost among several when its text no longer matches; the edit retargets it). Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

## Risks
### R1 Double-click is eaten or lands elsewhere
- Capture listeners run in install order. `commentThreads.ts` `intercept` (~557-575, registered ~637) stops `dblclick` on its highlights and badges. `imageRetarget.ts` (~535) and `gripDrag.ts` (~71) stop only on their own handles.
- The first click on an element with a thread opens the popover, which may then receive the second click: remember the element of the first press, do not trust the `dblclick` target. The second press also selects a word: `preventDefault` when `detail > 1` over an element.
- Call `commentThreads.makeWay()` before opening; it returns false when the popover holds an unsent reply: then open no field.
- The two clicks still post two `previewReveal`: expected.

### R2 The new module cannot lean on the pick
- `diagramPick` exists only when `commentsEnabled`, and its `hidden()` also covers `data-okf-show-comments="false"`. Build its own hits; test hidden and off (C11).

### R3 A new render while the field is open
- A content patch or a theme redraw replaces the diagram element and may raise the revision. A field that keeps the revision captured at open is refused on every later Enter, despite "Try again once it has refreshed".
- On update: find the element again (`hits.named`), place the field on it, and take the new revision and lines only when its stored text is unchanged; otherwise keep the old ones so the save is refused. The typed text stays.
- Also: Enter during IME composition must not save; Enter, Escape and Ctrl+Z in the field must not reach the page's key handlers (model: the reply box).

### R4 Sequence participant shown by id and named only by messages
- It needs a `participant A as New` line, and declaring it can reorder participants. A later declaration may keep the order, but I did not verify how Mermaid 13 treats one. Verify in Chromium (C13); the structure check reads the source, not the drawing, so it cannot catch a Mermaid-side difference.

### R5 Shared label span
- `a & b -->|x| c` makes several arrows from one span: rewording one changes the others, so the structure check refuses it, as specified. Give it a test. Same care for `-- text -->` and link ids `e1@`.

### R6 Thread targets
- Update every anchored thread whose markers surround this diagram at rank `target.diagram` and whose found element is the edited one: text, start, end, rank unchanged. Do it with comments hidden or off too, in one edit list, so one undo restores both.
- Thread blocks sit after the diagram, so label and target edits do not overlap. Columns stored for other elements of the same line go stale; they are still found by id, text and nearest.

### R7 What a new message type and label span touch
- `test/session/previewManager.test.ts`: `types.length` 64 -> 65, with its comment line.
- `test/session/modeGate.test.ts`: add to `READING_WRITES`; one class and one gate per validator.
- `test/core/protocol/hostToPage.test.ts`: one sample per host message type.
- Ratchet (800): `hostToPage.ts` 749 (about 12 lines of room in practice), `commentThreads.ts` 788 (add nothing), `sourceEdits.ts` 694 (hence the new handler file), `runtime.ts` 577.

### R8 Requirements and tests about double-click and pick
- `test/page/runtimeScroll.test.ts` and `test/page/pageSettings.test.ts` carry WORK-019 (a double-click posts nothing more): they stay true off a diagram label. REVIEW-091 tests must pass with their intent unchanged.

### R9 The clip gates the end
- See below. It needs the finished code, a real window and the maintainer: take it last, alone.

## Questions for the user
None now.

## Feature clip: what is needed before the take
1. Implementation done and green, then a VSIX from the branch (`just package`): the trial take needs it.
2. `just clip edit-mermaid-text doctor` then `setup`: Node 24, ffmpeg and ffprobe (both on PATH), work area at least 1920x1080 physical, screen unlocked, no other app-window test running; the take overwrites the clipboard.
3. Scripts in `docs/demo-video/clips/edit-mermaid-text/`: `scenario.mjs` (stage, settings, setup, run, verify, `checks`), the staged document, and the scripted agent that writes the file on disk. Model: `clips/comment-thread-in-file` (split editor left, Studio right).
4. Trial take proving the preview is in the screencast frames, the double-click and the keys reach the page, and the frame rate. The kit's `click()` sends no click count: use `page.mouse.dblclick` (or `down({clickCount: 2})`) and log it with `ev`. No kit change needed.
5. Storyboard draft in the CR work folder, outside the repository, with one trial picture per key moment: front matter, `## Clip` table, one section per beat (Time, filmed Shot, on-screen Text captions end to end, Badge per `press()`, one Zoom, Mark), expected result, review notes. Say why if over 12 s (limit 30 s).
6. The maintainer edits the on-screen rows and says done. Only then the take; the draft becomes `clip.md` ("The agent is scripted."), reviewed again before renders.

Beats from the spec: (1) diagram with many boxes and labelled arrows, readable at 960 px; (2) click a box, Comment "split in two", the scripted agent writes the file; (3) double-click another element, type, Enter, redrawn. The agent's rewrite must remove the thread and its markers as a real agent would.

## Evidence plan
Kind: new interaction in the preview, and the bytes it writes.
- Before (detached worktree of the base) and after (pushed head), taken by the Verifier per pull-request.guidelines.md, light and dark: the same diagram after a double-click on a box (before: only the Comment button; after: the field), on a labelled arrow, a refusal with its reason beside the field, and the redrawn diagram. Plus the file diff (label and thread target only).
- Tests: planner units per type and form, with byte-exact diffs on list item, quote and CRLF (C1, C3, C6, C13, C14); Chromium for drawn grammar characters and page behaviour (C2, C4, C5, C11, C12); one real VS Code scenario with real double-click, typing and one undo, beside `test/integration/realInput/diagramPick.ts` and registered in `realInput/run.ts` (C7).
- Gates: `just requirements-lint`, `just check`, CI, then `gh workflow run ci.yml --ref <branch> -f heavy=true` (C8); `just clip edit-mermaid-text check`, key frames of the three beats (C9, C10).
- Cannot be shown in a picture: single undo step, IME, following on scroll and zoom (tests only; two scroll positions if wanted).
- Memory is very low here: during coding run targeted tests only, and leave the real-window runs to CI except C7 and the clip, one at a time.

Checks run for this note: read-only reading and searching only. No test, build or lint was run.
