# CR-732 investigation (base 980b9446, read only, nothing run)
Smallest change: count a diagram file in the rank (parse only); the comment job reads the `.mmd` under the render's rules; file verdicts travel with each kept read and open box; a moved element is followed from old to new file text; the page picks on file diagrams instead of following their link. No new job kind, no `.mmd` write.
Questions for the user: none (the specification leaves none open).
- R1 Rank: every place that counts diagrams must agree
- R2 Kept and in-flight reads go stale when only the `.mmd` changes
- R3 A plain file read misses the cumulative include budget
- R4 Box open: the file and the document can both change
- R5 Click handlers: file link, Ctrl/Cmd, highlight over a link
- R6 Existing tests assert the old click and refusal
- R7 Listing cost, page cache and marker repair
- R8 Source files near the 800-line limit

## Smallest change, in order

1. Rank (`core`). `walk` (`core/comments/inFileSource.ts` ~181-234) also counts a node for which `diagramFileRequest(node, parent)` (`core/render/diagramSites.ts` 58-68) answers, and keeps the request instead of a source. No file read, so an unreadable file counts; an empty directive and included content do not. `parent` must now reach `walk`. `noteWrapped` marks it as a diagram (`loneDiagram`).
2. Refusal marker. `refusalNode` for a refused file (`core/render/diagramFigures.ts` 137-149, not the empty directive at 296-300) gets a new presence attribute, allowed in `core/directives/diagram.ts` 39-44. Not `data-diagram-file`: its sanitizer rule keeps relative paths only, and a refused request may be absolute.
3. File step. Keep the parse cached by source; add a step, run per call inside the job, that resolves the file diagrams a thread or plan lands on and records text or refusal. The `read` job gets the `view` that plan jobs already have (`commentJobs.ts`). Used by listing, `standsOnElement`, `planDiagramRetarget` (no context today), and `answerOf`'s `after`. Skipped when no thread or plan lands on a file diagram.
4. Rules of the render. Export from `core/render` one function that runs the renderer's passes up to "includes" (`expandIncludes` + `resolveDiagramFiles`) and returns text or refusal per request of the previewed document (R3).
5. Validity. `renderPreviewSource` (`renderPipeline.ts` 253-281) wraps `context.readDiagramFile` for the previewed document and returns a request-to-text-or-refusal table kept on the stage; incremental cache hits also go through it (`incrementalRender.ts` 470-489). The host reuses a kept or in-flight read, and a box keeps its text, only with that table.
6. Follow. `planPassage`/`follow` (`commentPassage.ts`) get a file path: old file text of the box against the file text at save (`followRange`, then `isTargetElement`), also when the document text is unchanged, combined with the existing document follow.
7. Page. `DIAGRAM` includes file diagrams for picking, highlight, badge and rank; `diagramsIn`/`diagramsBetween` also count the refusal marker; `sourceOf` finds the source panel beside `a.myst-diagram-file`; click rules (R5).

## Files and entry points

- `core/comments/`: `inFileSource.ts` (`writtenDiagram`, `noteWrapped`, `walk`, `readThreadSource`, `findElements` 313-329, synchronous today), `commentJobs.ts`, `targetPlans.ts` 40-77, `commentPassage.ts` 154-264, `diagramPassage.ts`, `shownCode.ts` 61-64. `inFileSource.ts` is at 551 lines: room, but the file step reads better as its own module.
- `core/render/`: `diagramFiles.ts`, `mystRenderer.ts` 149-253 and pass list ~357-392, `renderPipeline.ts`, `diagramFigures.ts`, `diagramSites.ts`, `mystRenderContext.ts` (`readDiagramFile`).
- Workers: `renderWorkerProtocol.ts`, `node-services/renderWorker.ts` already give comment jobs a file access; the Node worker reads the disk, as renders do.
- `session/`: `features/commentWork.ts` (`askThreads` sends no view, `readThreads`, `listThreads` 82-98, `commentViewOf`), `features/commentBoxes.ts` (`rememberShownText` 53-60, `openBox` 87-94, `locatePassage` 110-126), `features/comments.ts` (`post` 196-218, `handleCreate`), `features/documentComments.ts`, `features/rendering.ts` (~380, sets the stage then schedules comments).
- `page/modules/`: `diagramElements.ts` 12-41, `diagramHit.ts` (`sourceOf` 82-90), `diagramPick.ts` (`press` 284-325), `commentThreads.ts` (`intercept` 557-565), `commentPlan.ts` 297-300 and ~581.
- Outside `src/`: the requirements, docs, writing skill, review skill, glossary and CHANGELOG lines the specification names; `just requirements-update` and a dated log entry.

## Risks

### R1 Rank: every place that counts diagrams must agree
Found by searching the rank and its counters in `src/`: `inFileSource.ts` 320-324 (`findElements`), `noteWrapped` (`loneDiagram`), `diagramPassage.ts` 45-123 (`placedDiagrams`, `rankInBlock`), `commentPassage.ts` 184, `shownCode.ts` 63 (today excludes `data-diagram-file`), `targetPlans.ts` 58, `diagramElements.ts` 12-41, `diagramPick.ts` 115-121, 275, 321, `commentPlan.ts` 298-299 and 581. Miss one and a thread lands on the neighbouring diagram. Accepted by the specification: a thread written by an unreleased build around a file and a diagram can move to another diagram; the PR says so.

### R2 Kept and in-flight reads go stale when only the `.mmd` changes
`knownThreadRead`, the four `recentReads` and the join in `listThreads` are keyed by document text alone. Without item 5 a changed or newly appearing file leaves old elements or "Target not found". `commentViewOf` uses `preview.stage!`: a listing with no stage (failed render) must not require files. A file can also change between the render and the job's read; the next render corrects it, and the verdict table stops the reuse.

### R3 A plain file read misses the cumulative include budget
`context.readDiagramFile` checks folders and size; the budget (expansions and total characters) is spent in `diagramFiles.ts`/`mystRenderer.ts` across includes, chart data and diagram files in document order. The specification asks for the render's rules, so item 4 runs that pass and does not re-implement the count.

### R4 Box open: the file and the document can both change
`planPassage` goes straight to `planAt` when the held document text is unchanged, so a moved element in the file would be refused. A re-render for a file change keeps the document revision, and `openBox` picks the shown text by document and revision: it must take the files of the render the box was drawn from, and `rememberShownText` must not dedup two renders that differ only by a file. The specification prescribes old against new text; searching the identity in the new file alone would be smaller but picks a twin when the element was edited.

### R5 Click handlers: file link, Ctrl/Cmd, highlight over a link
`diagramPick.press` halts the event only on a highlight, so a plain pick on a file diagram would also reach `linkNavigation` and open the file: halt on every offered pick. It has no Ctrl/Cmd test: return early. `commentThreads.intercept` has none either, so Ctrl/Cmd on a highlight over a link would open the thread: let it pass on a file link, also when no comment is offered. A plain click on a highlight still opens the thread then. Edit mode is unchanged.

### R6 Existing tests assert the old click and refusal
`test/page/diagramPickInChromium.test.ts` 631-654 expects nothing on a diagram file (changes; the PR says why). `test/walks/diagrams.test.ts` 450-468 and `test/integration/acceptance/diagrams.acceptance.ts` 533-549 click the middle of `A[Client] --> B[Server]`, where the arrow is: click beside the elements and add the element case. `diagramFileClick`, `excalidrawClick`, `drawioClick` keep their cases.

### R7 Listing cost, page cache and marker repair
The file step runs on each listing whose threads land on a file diagram, and includes expansion reads included files too: keep it gated (item 3) and off the host when there is a worker. `inFilePlacement.ts` ~433 (`READS_FILES`, `holdable`): a file refused outside the root has no dependency, so check that a held page does not keep a stale verdict. `hostEvents.ts` 399-411 (repair on save) needs the parse only and must read no diagram file.

### R8 Source files near the 800-line limit
`commentCompose.ts` 792, `commentThreads.ts` 788, `comments.ts` 746 (`just check-limits`, none on the baseline): put new behaviour in other modules; `commentThreads.ts` has room for the Ctrl/Cmd test only.

## Questions only the user can answer

None.

## Evidence plan

Kind of change: feature in the preview (picking, highlight, click behaviour) with session and core work; visible.

- Before (detached worktree of the base) and after (pushed head), same scenario: a `.mmd` diagram and the same diagram written in the document. Before: no highlight or Comment button on the file one. After: a highlighted and a picked element with its Comment button, next to the written one, light and dark (C9).
- Technique, per "Screenshots in the PR" of `pull-request.guidelines.md`: a targeted visual scenario (beside `test/visual/diagramPickScenarios.ts`, with a `.mmd` side file as `104-diagram-files.md` does), pictures in `work/verifier/evidence/`, paths free of the user name.
- Click table and rank: Chromium tests in `test/page/`; thread forms, file changes, box open and `.mmd` bytes unchanged: `test/session/`; real VS Code: `test/integration/realInput/` and the heavy CI run (C8).
- Cannot be shown by a picture: the file is never written, the rank parity of worker and host, refusals by budget, and what a click opens. Tests show them.
