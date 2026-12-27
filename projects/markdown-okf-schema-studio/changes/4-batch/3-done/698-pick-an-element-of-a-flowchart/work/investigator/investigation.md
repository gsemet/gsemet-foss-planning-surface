# CR-698 investigation (base 0c9cb4a6: the read side is there, nothing of the spec's "ready" column to report missing)
Smallest change: accept a diagram target in the messages; host: Save and Set target branches, each checked by re-reading the written text;
page: a new `diagramPick.ts` (outline, hit test, Comment, Set target) reusing the CR-696 reader, `Drawing.find` and the comment box.
Questions for the user: none.
R1 The three files to wire into are near 800 lines
R2 Highlights and comment threads take the click first
R3 A second Set target collides with the code one
R4 A diagram draft falls into code and picture paths
R5 A stale Save or Set target lands on another element
R6 Page and host must count the same positions
R7 The diagram rank is per top-level block
R8 The Comment button name is set once
R9 One assertion of the read side changes
R10 Visual fixture 45 is shared
R11 Arrow hit test and lazy reading are new

## Smallest change

- **core.** Export `isDiagramTarget` (`comments/diagramTarget.ts:54`). Accept it in `protocol/commentMessages.ts` (`CommentBoxPlace.target`, `isPlace` :166), `pageToHost.ts` (:383-409) and `pageToHostMessages.ts` (:405-468). Widen `planRetarget` (`inFileFormat.ts:189`, typed `CodeTarget`; `serializeTarget` already writes a diagram one). In `inFileSource.ts`, record "these markers wrap one diagram and nothing else" beside `lonePicture` (`noteWrapped`, :340-370). In `shownCode.ts`, add `diagramsBeforeMarker` beside `codesBeforeMarker`, skipping file, included and other non-document diagrams.
- **session, Save.** `features/commentPassage.ts`: a `followDiagramPassage` before the code one in `follow()` (:150; element positions to document offsets, then `followRange`); a diagram branch in `planAt` (:166). The page sends the rank within its top-level block; the host subtracts the diagrams before the start marker.
- **session, check.** Write the thread, call `readThreadSource` on the result, and require `thread.element` with the sent kind, id, ends, text, start and end. This covers "is a flowchart" and "is that element" with no new diagram list; the last reads are cached.
- **session, Set target.** A `planDiagramRetarget` in `features/documentComments.ts` (beside `planCodeRetarget` :166) and a branch in `handleRetarget` (`comments.ts:741`), with the same check. The thread must hold a diagram target, or none and the lone-diagram flag, at rank 1. Post `wrapsOneDiagram` (`postedDocumentThreads` :99).
- **page.** `diagramPick.ts`, installed in `runtime.ts` beside `installImageDrawing` (:215), before `installCommentThreads` (:220). It reads `readFlowchart` on the source panel next to the diagram and ties elements to the drawing with `diagramElements.ts`. The draft goes through a path like `openPicture` (`commentCompose.ts:555`). Also: `commentThreadData.ts`, the target type in `commentDrafts.ts:46`, styles in `core/preview/styles/reviewCommentStyles.ts`, "which thread holds this element" from `diagramOverlay.ts`.

## Files and entry points

- Read side to reuse: `core/comments/{diagramTarget,flowchartSource,inFileSource,inFileThreads}.ts`, `page/modules/{diagramElements,diagramOverlay,commentPlan}.ts`.
- Message gates: `session/modeGate.ts:73-80` (create and retarget need writing; no change). `host-web/webPanel.ts` ~278 rewrites `target.src` for pictures: check its guard lets a diagram target through.
- Tests: `test/session/diagramComments.test.ts`, `test/core/protocol/pageToHost.test.ts` (:373-414), `test/page/{diagramElementsInChromium,flowchartElementsInChromium}.test.ts` (harness to copy), `test/integration/realInput/run.ts`, `test/visual/fixtures/45-review-threads.md` with `test/visual/scenarioAssertions.ts` (:449-485).
- Docs and requirements as the spec lists: `docs/user/review-comments.md` (:123 "not shown ... over diagrams"), `.agents/glossary/common.md`, `CHANGELOG.md`, StRS-REVIEW-002, the listed SwRS, two new SwRS, `requirements/tiers/log.md`.

## Risks

### R1 The three files to wire into are near 800 lines
`commentCompose.ts` 783, `commentThreads.ts` 777, `comments.ts` 760 (limit 800, the baseline only shrinks). Picking, hit test and Set target go in new modules; the old files get a few wiring lines, and maybe need a small extraction first.

### R2 Highlights and comment threads take the click first
Highlight boxes take pointer events, and the capture listener `intercept` (`commentThreads.ts:550`) stops a click on them. The rule "the element under the pointer decides, on a highlight too" needs the pick listener registered earlier. `openThread` toggles: calling it on the open thread closes it. A plain pick click must keep propagating (`features/pageInput.ts` :278 reveals the source line).

### R3 A second Set target collides with the code one
`codeRetarget.ts` listens in capture on `[data-okf-comment-retarget]` and calls `stop`; `pressOutside` (`commentThreads.ts:674`) exempts that attribute. A diagram button must not be swallowed, and must not close the popover. Pressing a drawing closes the popover (or asks "Discard this reply?"), so "just closed by that click" needs the `closed(thread, why)` hook and `kept` logic (`commentThreads.ts` `close`). The new result and pending state also go through `result()` and `pendingFor`.

### R4 A diagram draft falls into code and picture paths
`follow()` sends any non-picture target of a block selection to the code follower. `commentCompose` `show()` (:611) restores only picture drafts after a reload, so REVIEW-085 needs an element branch. Cmd/Ctrl+Alt+M calls `open()`, which needs a text selection. `findRetargetable` skips diagram-target threads, so `retarget` cannot say a diagram thread takes Set target.

### R5 A stale Save or Set target lands on another element
`planPassage` retries with `planAt(..., true)`, and `findDiagramTarget` falls back to text and to the nearest start. Both fit reading, not writing: require the exact positions, id and ends. A renamed element is a conflict, a labelled arrow included.

### R6 Page and host must count the same positions
Positions are relative to the drawing source: a directive drops options and leading blank lines and trims the end. Cover directive options, colon fences, fences in lists and quotes, CRLF and a multi-line edit above the element.

### R7 The diagram rank is per top-level block
Count inside the top-level child of the content, not inside the figure; leave out file, included and comparison-side diagrams. Test two diagrams in one list item or quote, with markers around the block.

### R8 The Comment button name is set once
`commentCompose.ts:293` sets "Add a comment on the selected text" at creation only; it is the one place in `src`, `test` and `docs` with that string. The spec wants a button that goes from one use to the other to change name: set it on every show.

### R9 One assertion of the read side changes
`test/session/diagramComments.test.ts:77-87` asserts create and retarget with a diagram target are dropped (lines 83 and 86). The intent changes with this CR: state it in the PR. A malformed target must still be dropped.

### R10 Visual fixture 45 is shared
It holds no flowchart today. Image frame, text grip, marks hidden, contrast and code scenarios use it. Append the flowchart at the end so the posted thread lines (13 to 73 in `scenarioAssertions.ts`) stay, post the diagram thread only in the new scenarios, and re-run all the fixture's scenarios.

### R11 Arrow hit test and lazy reading are new
`diagramElements.ts` gives an arrow's path, transform, length and label, not a distance to the pointer: sample the path for the 6 CSS px rule, at every zoom. Read element places only when the pointer enters a diagram (C7 counts it). The page bundle gains `flowchartSource.ts`: run `just check-browser`.

## Questions only the user can answer

None. The spec settles behaviour and wording, including the three StRS-REVIEW-002 texts.

## Evidence plan

Kind: a new user-visible page feature and a new host write.

| Before (base) | After | Shown by |
|---|---|---|
| Pointer and click on a flowchart element show nothing | Outline, Comment beside, box quoting the element, Save | C7, C19, C20: a new Chromium test in `test/page/`; visual screenshots |
| A message with a diagram target is dropped | It is accepted; the file gets markers around the block and the `<target>` | C5, C6: session and protocol tests |
| A diagram thread takes no Set target | Set target moves `<target>` alone, one undo step, refusals keep the file | C10: session and Chromium tests |
| Same in real VS Code | Pick, save and move with real input | C14: scenario in `test/integration/realInput/`, green with `gh workflow run ci.yml --ref <branch> -f heavy=true` before ready |

- Each behaviour has a test that fails on the base.
- Screenshots ("Screenshots in the PR" of `pull-request.guidelines.md`): the Verifier takes them, before on a detached worktree of the base and after at the pushed head, light and dark, into `work/verifier/evidence/`: hover outline, picked element with Comment, Set target beside, saved highlight. Compare with tabs A and B of `prototypes/01-pick-element/index.html` and name the differences in the PR.
- Then `just requirements-lint` (C17), `just check` and green CI (C18).
- Stills cannot show the outline following the pointer, the 6 px arrow tolerance, or the source line revealed in the text editor: tests carry those.
