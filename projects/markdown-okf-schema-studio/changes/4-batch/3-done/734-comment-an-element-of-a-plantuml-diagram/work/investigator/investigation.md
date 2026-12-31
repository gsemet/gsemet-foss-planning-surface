# CR-734 investigation
Smallest change (5 source files; no new message, setting or `<target>` attribute):
1. host: `.puml` takes the `.mmd` file path (`inFileSource.ts`, `diagramFileElements.ts`, `diagramPassage.ts`).
2. reader: drop a leading BOM (`plantUmlSource.ts`); above `@startuml` define nothing (`plantUmlLines.ts`).
3. page: `diagramHit.ts` stops excluding a PlantUML diagram with `data-diagram-file`.
Questions for the user: none.
Risk R1: lines above `@startuml` hide elements today (probed).
Risk R2: a byte order mark shifts columns (probed).
Risk R3: the reader fix also changes diagrams written in the document.
Risk R4: following a `.puml` edit reads it as Mermaid, with column sums of its own.
Risk R5: tests and one unreleased CHANGELOG line say a `.puml` file offers nothing.

## Files and entry points

Paths are relative to the worktree. Line numbers are at base `chantier/batch-16/cr-733-...` as checked out.

Host (`src/core/comments/`):
- `inFileSource.ts` `findElements` (~353): sets `thread.fileDiagram` for Mermaid files only. Accept PlantUML; fix the comment.
- `diagramFileElements.ts` `findFileElements` (~39): `diagram?.kind !== "mermaid"`. Accept PlantUML. Its `charts` cache is keyed by text alone: key by kind and text.
- `diagramPassage.ts` `followFileDiagram` (~188-201): `readDiagram(..., "mermaid")` twice. Use `picked.kind`.

Generic already, no change expected: `diagramOf` and `diagramFileRequest` (all forms), `shownCode.ts` `diagramsByThread` and `drawnDiagramFiles`, `commentBoxes.ts`, `commentWork.ts`, `targetPlans.ts` `standsOnElement` (create and Set target checks), `renderPipeline.ts` `diagramFiles`. The host render reads no included file: `plantUmlIncludes.ts` is imported only by the JAR renderer.

Side effect to know: a document with an element thread on a `.puml` diagram now depends on files, so `commentWork.ts` does not reuse its read and renders again, as for `.mmd`.

Page (`src/page/modules/`):
- `diagramHit.ts` `read` (~101-103): remove the `data-diagram-file` exclusion and its comment.
- The specification also names `DIAGRAM` in `diagramElements.ts`. At this base it is `.myst-diagram, [data-diagram-refused]` and already counts files: nothing to change there. `createDrawings.tie` has no file exclusion either.
- Generic already (read, not run): `diagramPick.ts` (handles `a.myst-diagram-file`, Ctrl/Cmd), `diagramOverlay.ts`, `plantUmlTie.ts`, `diagramLayout.ts` `diagramSourceText` (reads the panel after the file link, makes LF), `plantumlDiagram.ts` (cache key holds the base).
- Line shift: nothing to write. `plantUmlLines.ts` `uncommented` already counts rows from the first line that `trim()` keeps, for a fence and a file alike.

None of `commentCompose.ts`, `commentThreads.ts`, `session/features/comments.ts` is touched. No session or protocol change.

## Risks

What the change moves: the kind gate, and the text a `.puml` position is counted in. Searched: the `"mermaid"` gates (the four places above), and `readDiagram(` / `diagramSourceText` callers.

Probe: `node work/scratch/probe-reader.mjs <worktree>` runs `readPlantUml` as it is (CR folder, nothing written in the worktree). The engine was not run.

### R1: lines above `@startuml`
`plantUmlLines` handles every `!` line before it looks at whether it is inside the block.
- `!define NAME Other` above: `class NAME` and its arrow are not listed. The specification says `NAME` stays `NAME`.
- An unclosed `!procedure p()` or `!$v = {` above: nothing is listed at all.
- `!include` above: listing and rows are right, `includes` is true.
- Free text above: listing and rows are right.

Fix: above the first `@startuml` (only when there is one), add no macro, body or value. Keep `includes ||= include` there, so the doubt rule stays careful. What the engine does with `!include`, `!procedure` and `!$v` written there is not measured: probe it for C6.

### R2: byte order mark
A BOM in front of `@startuml` does no harm. With no `@startuml`, `Alice -> Bob : hi` lists `Alice` at line 1, column 2: the stored column would be one too far.
Fix: `readPlantUml` drops a leading U+FEFF. That covers the page listing and the host listing. Rows do not move (`trim()` already treats it as blank). Do not change what a Mermaid file does: its stored columns would move.

### R3: shared reader
The R1 fix also applies to a PlantUML diagram written in the document: a `!define` above `@startuml` in a fence no longer hides a name. That matches the engine as the specification measured it, for files. I found no test fixture with a definition above `@startuml` (text search, not a test run). Cover it with a core test and name it in the PR.

### R4: following a `.puml` edit
`followFileDiagram` computes offsets with `textLines` and `positionOf` on `oldFile` and `newFile`, not on the text the reader saw. With R2 fixed in the reader only, a line 1 element of a file with a BOM and no `@startuml` would be off by one and end as "changed". For PlantUML, drop the BOM from both texts there too. CRLF is already made LF (`lfText`, `files.read`).

### R5: tests and texts that say a `.puml` file offers nothing
Tests whose assertion must flip (C17, the PR says why for each):
- `test/page/plantUmlPickInChromium.test.ts`: `shapes.puml` in `NOT_OFFERED` (~222) and the C14 test (~273).
- `test/page/diagramPickInChromium.test.ts` (~918-925): `flow.puml`.
- `test/session/diagramFileComments.test.ts` (~262-265): the `a.puml` row. Its `TYPES`, `setup` and CRLF helpers serve C1-C3.

`CHANGELOG.md`, `## Unreleased`: the CR-733 line says a `.puml` file takes a comment on the whole diagram only. Drop that clause when adding the new `feat` line, or the same release notes say both.

Texts to change are those the specification lists. Found at: `docs/user/review-comments.md` ~436-587, `docs/cfm/0.2/index.md` ~268 and ~438-488 (with its spec examples), `skills/review/SKILL.md` ~138-140 (at its line limit), the writing skill `SKILL.md` ~50 and ~147 and `references/examples.md` ~250-270, requirements REVIEW-087 to -092 and DIAG-036, StRS-DIAG-007 path S3.

## Questions only the user can answer

None.

## Evidence plan

Kind: a user-visible feature of the preview and of review comments, with its documents.

Before and after, following "Screenshots in the PR" of `pull-request.guidelines.md`:
- Before (detached worktree of the base): a `.puml` diagram shows no element outline, highlight or Comment button.
- After (pushed head): the highlight of a commented box and a picked arrow with its Comment button, light and dark, next to the same diagram written in the document (C15).
- Technique: new scenarios beside the six PlantUML ones of `test/visual/diagramPickScenarios.ts`, with a fixture that draws a `.puml` file with lines above `@startuml`; a targeted run, or the CI visual artifacts. Pictures go to `work/verifier/evidence/`.

Behaviour that a picture does not show:
- Stored thread, unchanged `.puml` bytes, following a file edit: `test/session` (C1-C3).
- Positions (blank lines, `!define`, BOM, CRLF, several blocks, `newpage`): `test/core/comments` and Chromium (C6).
- Click table, includes, JAR stand-in, not-offered cases: `test/page` in Chromium (C5-C12).
- Real window: `test/integration/realInput/` and the path S3 walk and acceptance test (C13, C14), then `gh workflow run ci.yml --ref <branch> -f heavy=true`.
- `just requirements-lint` and `just check`.

Cannot be shown: a drawing made by a real PlantUML JAR or command (P3). A test program that returns a prepared built-in SVG stands in.
