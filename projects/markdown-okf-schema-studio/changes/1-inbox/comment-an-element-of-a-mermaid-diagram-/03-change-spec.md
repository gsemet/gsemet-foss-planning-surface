# Comment an element of a Mermaid diagram kept in a .mmd file

Short name: `mmd-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order:

- **After** CR-717 (`upgrade-mermaid-13-and-test-electron-4`, Mermaid 13), then
  `comment-an-element-of-the-other-diagram-` (short name `diagram-elements`), whose branch is the base of this one.
- **After CR-728** too (`comment-threads-off-the-host-thread`, queued in batch-16). It moves the listing of threads
  and the planning of a comment to the render worker, and this change adds the file reads there. The code of this
  change starts on a base that holds CR-728.
- **Before** `comment-an-element-of-a-plantuml-box-and` (`plantuml-elements`), stacked on this one.

Code read at `main` `f341e193`, before CR-717, CR-728 and `diagram-elements`: names, places and line counts may have
moved on the base branch. What CR-728 delivers is taken from its specification: read its code first. Requirement ids
are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is `SwRS-MDOKFSTUDIO-DIAG-NNN`.

## Goal

A diagram can be written in the Markdown document, or kept in its own `.mmd` file that the document shows. On the
base branch, a reviewer can comment one element of a flowchart, sequence, class, state or ER diagram written in the
document. For a diagram kept in a file, only the whole diagram can be commented.

After this change, the reviewer points at a box, an arrow or a group of a diagram drawn from a `.mmd` file, clicks
it, presses **Comment** and saves, exactly as on a diagram of the document. The thread is stored in the Markdown
document. The `.mmd` file is never written. A click beside the elements still opens the file.

## Decisions

Q numbers are the answers `diagram-elements-Q…` of the grill this change was split from, M numbers the answers
`mmd-elements-Q…` of this change; "finding" is a finding of the spec critic of 2026-12-27.

1. **Q2**: diagrams kept in their own file are included. Here: `.mmd` files, for all five types: flowchart,
   sequence, class, state and ER.
2. **Q4**: Mermaid and PlantUML both ship in 1.19.0. This change is the Mermaid file part.
3. **Q10**: in reading mode, a click on an element of a `.mmd` diagram picks it. A click beside every element, or a
   Ctrl or Cmd click, still opens the file.
4. **Q13**, rank: a diagram file counts in the rank, also when it cannot be read.
5. **Q16**: 1.19.0 waits for Mermaid 13, then for these changes.
6. **Finding 4**: the two walks of CR-704 that click the centre of `flow.mmd` change their click, and the walk of
   path S3 covers the new case (C6).
7. **Finding 5**: CR-728 is named above, and the file rules hold for the listing and the planning in its worker.
8. **Finding 6**: a diagram with more than 500 arrows offers no element, whatever its type. The limit is the same
   for a diagram in a file.
9. **Finding 7**: the CFM 0.2 text and the writing skill are updated where they speak of these diagrams (see
   "Documentation").
10. **M1**: CR-728 goes first, this change after it.
11. **M2**: a plain click on a highlighted element opens its thread, also when no new comment can be offered. A Ctrl
    or Cmd click opens the file.

What an element is, its stored text, how it is found again and what is never an element are those of
`diagram-elements`, unchanged. In short: a participant, a class, a state or an entity is a `box`; a message, a
relation or a transition is an `arrow`; a group is a `subgraph`. Notes, `alt` / `loop` / `opt` blocks, `[*]`,
`<<choice>>`, `<<fork>>` and `<<join>>`, concurrent regions, an untitled colourless `box` and the interface circle of
a class diagram (`bar ()-- foo`) are not elements; arrows to `[*]`, `<<choice>>`, `<<fork>>`, `<<join>>` and an
interface circle are. An element the base branch cannot tie to its source on Mermaid 13 is not pickable in a file
either.

## What changes, by area

### What is stored

The forms are those that draw a `.mmd` file today: `{mermaid} path`, an image link alone in its paragraph, and the
picture of `{figure}` or `{image}`.

- The markers go around the top-level block that names the file. The thread block follows, as for a diagram of the
  document, with the same `<target kind="diagram" …>`. The format gets no new attribute: the file is the one the
  block names.
- `start` and `end` count in the text of the file, as its "Diagram source" panel shows it, from its first line.

### The rank of a diagram

A diagram file now counts among the diagrams between the markers, whatever its kind (`.mmd`, `.puml`, draw.io,
Excalidraw, chart) and also when it cannot be read. An empty diagram directive still does not count, nor does
included content.

- Every place that counts must give the same rank: `writtenDiagram` and `walk` (`src/core/comments/inFileSource.ts`),
  `diagramsBeforeMarker` (`src/core/comments/shownCode.ts`), `diagramsIn` and `diagramsBetween`
  (`src/page/modules/diagramElements.ts`). `diagramFileRequest` (`src/core/render/diagramSites.ts`) already tells
  which nodes name a diagram file.
- A refused file and an empty directive are both drawn as `.myst-diagram-file-error` by `refusalNode`
  (`src/core/render/diagramFigures.ts`). The page must be able to tell them apart. A new attribute must also pass
  the sanitizer, whose allowed list is in `src/core/directives/diagram.ts`.
- A thread written by an unreleased build around both a file and a diagram of the document can then point to
  another diagram. The PR says so.
- Markers around one diagram file and nothing else count as wrapping one diagram (`loneDiagram`), so **Set target**
  can narrow a thread on the whole diagram.

### Reading the file

Three pieces of work are given the text of the document alone and need the files too: listing the threads, checking
that a new comment stands on its element, and planning **Set target**. On `main` they are `postedDocumentThreads`,
`standsOnElement` and `planDiagramRetarget` (`src/session/features/documentComments.ts`). CR-728 runs this work as
jobs of the render worker, and moves the planners those jobs need to `src/core/comments/`.

- **Who reads.** The job that lists or plans reads the file, under the rules of the render
  (`src/core/render/diagramFiles.ts`: allowed folders, size, include budget) and in no other way. The page never
  sends the text of a file.
- **Where it reads.** As a render does in the same place: the Node worker (`src/node-services/renderWorker.ts`) has
  file access of its own; the web worker asks the host, through the file queries of
  `src/core/render/renderWorkerProtocol.ts`; without a worker, the same work runs on the host.
- **A file the render refuses** (missing, not allowed, too large, over the budget) gives no element. The thread
  stays on the diagram with "Target not found", and is not orphaned.
- **What the kept reads depend on.** `readThreadSource` keeps its last four results by the text of the document
  alone (`recentReads`), and CR-728 fills those of the host from the worker's answers. A result that depends on a
  file must also depend on the text of that file, or on its refusal, in the worker and on the host: an unchanged
  document must not bring back the elements of the old file.
- **Marker repair on file save** (`onDocumentWillSave` in `src/session/hostEvents.ts`) stays on the host and uses the
  reads kept there. It needs no element, so it reads no diagram file. As CR-728 asks, it still makes no parse for a
  text whose threads were just listed and that needs no repair.
- **A changed file.** The preview already renders again when the file changes, appears or disappears. The threads
  must then be told to the page from the new text.

### The file changes while the comment box is open

The outcomes are those of a diagram of the document (REVIEW-084):

- an element that only moved is followed, and saved at its new place;
- an element whose text, id or ends changed is a conflict: nothing is written, the typed text is kept, and the
  shipped alert and **Select again** show.

`followDiagramPassage` (`src/core/comments/diagramPassage.ts`) looks for the source in the lines of the old and the
new document, so it cannot serve a file. A file needs its own way: the text the page was drawn from when the box
opened, against the text at the save. On `main` the host keeps only the document text of a box
(`src/session/features/commentBoxes.ts`). The plan runs in the worker, so the file text kept for the box must reach
it with the job. Both can change at once: the block may move in the document while the element moves in the file.

### Page (`src/page/modules/`)

- **`diagramHit.ts`**: `sourceOf` looks for the source panel among the siblings of the diagram. For a file, the
  panel follows the link around the diagram (`a.myst-diagram-file` around `div.myst-diagram`, then
  `details.myst-diagram-source`).
- **`diagramElements.ts`**: `DIAGRAM` excludes diagram files today. They are now included for picking, highlights,
  badges and the rank. Only a Mermaid file offers elements.
- **`diagramPick.ts`**, `press`: see the next section.
- The outline, the order box, arrow, innermost subgraph, the 6-pixel reach, **Comment**, **Set target**, the badge
  and every text stay those of a diagram of the document.
- Size limit of 800 lines: `commentCompose.ts` (792), `commentThreads.ts` (788) and
  `src/session/features/comments.ts` (762) are close to it. New behaviour goes in other modules, and the size
  baseline does not grow.

### A click on a diagram drawn from a `.mmd` file

The diagram is a link that opens its file. In reading mode (Q10), with "no comment offered" for a preview that
cannot write, a comment box already open or a save in flight:

| Click | On an element without a thread | On an element with a thread | Beside every element |
| --- | --- | --- | --- |
| plain, comments offered | picks it; the file does not open | opens its thread; the file does not open | opens the file |
| Ctrl or Cmd | opens the file | opens the file | opens the file |
| plain, comments hidden or turned off | opens the file | opens the file (no highlight shows) | opens the file |
| plain, no comment offered | opens the file | on its highlight, opens its thread; the file does not open (M2) | opens the file |

- Where no comment is offered, the highlight itself takes the plain click, as on a diagram of the document. A click
  on a box without a thread, inside a highlighted group, is then on the highlight of the group and opens its thread.
- A pick still reveals the source line of the block in the text editor, as on a diagram of the document.
- Three things in `press` go against this table today. A pick on an element without a highlight does not stop the
  link, so the file would open too. A Ctrl or Cmd click is treated as a plain one. A highlight stands above the
  link, so a Ctrl or Cmd click on it must be made to open the file, also where no comment is offered.
- Edit mode does not change: a plain click opens the source editor of the block, a Ctrl or Cmd click on the drawing
  opens the file, and a saved highlight opens its thread.
- A click on a diagram file of another kind, or on a Mermaid diagram of another type, does what it does today.

### Still not offered

- Every other Mermaid type, and a diagram with more than 500 arrows.
- Files of every other kind (`.puml`, draw.io, Excalidraw, charts).
- Included content, a `.mmd` file named by an included document too.
- The old side of a comparison, edit mode, a diagram that failed to draw, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved): no authored text changes. The base branch writes its two approved
  sentences with "a Mermaid box-and-arrow diagram", which covers a diagram in a file.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed, not approved): path S3, step 1 says that the file opens when the writer
  clicks the diagram. It gets the case of an element of a Mermaid file, and its use case diagram stays in agreement.
- **DIAG-036**: its normative sentence, repeated in `description`; S1, where a click opens the file in every case;
  and the sentence that says the click is the same for every kind of diagram read from a file.
- **REVIEW-087**: S4 (the rank: a diagram file now counts, an empty directive does not) and S5 (line 1 in a file).
- **REVIEW-091**: S1 (the source may be in a file) and S4, which refuses a diagram file.
- **REVIEW-088, -089, -090, -092**: where they state where the source is, or which diagrams have elements.
- **REVIEW-084, -085, -015, -045, -047 and -076**: where they state it.
- A new SwRS is made with `okfreq new` only where none of these fits.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`, section "An element of a diagram": the definition that wants the source "written in the
  document", the source of a diagram file and its line 1, the rank rule ("A diagram file … do not count"), and
  step 4 of the finding rule (a file that cannot be read). Also the sentence of the page that lists "a target on an
  element of any other diagram" among what 0.2 does not define, so that it stays true for files. The version stays
  "0.2, draft", under the version rule of "The CFM specification" in `CONTRIBUTING.md`. `docs/cfm/0.1/` does not
  change.
- `docs/user/review-comments.md`: "Pick an element and comment it" (nothing is offered "on a diagram file"), "What
  the file holds" ("A diagram read from a file does not count"; where the positions count), and what happens when
  the file changes.
- `docs/user/mermaid.md`, "Clicks": what a click does on an element of a `.mmd` diagram, and beside.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the "Review threads" sentence of `SKILL.md`,
  and the text before the element example of `references/examples.md` (a fence or a `{mermaid}` directive).
- `skills/review/SKILL.md`: the paragraph on `<target kind="diagram">` says that the positions count in the file.
  The skill is at its limit of 160 lines: reword, do not extend.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- The elements of the four new types and how they are read or found in a drawing (`diagram-elements`).
- PlantUML, in the document or in a file (`plantuml-elements`); draw.io, Excalidraw, charts, other Mermaid types.
- Writing in a `.mmd` file, or showing threads when that file is opened alone.
- Moving the listing or the planning off the host thread (CR-728, done before this change).
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- Changing how a diagram is drawn, or which files may be read; a new CFM version; a feature clip.

## Evidence

A check that guards a shipped file reads that file at the head under test, not a copy. "Chromium" is the real page
bundle in the headless browser of `test/page/`, with the Mermaid version that CR-717 locks.

- **C1**: `test/session/`, for each of the three forms, and for each of the five types by one form at least: the
  create writes the markers and the thread block in the Markdown document only, one undo removes them, and the
  `.mmd` file keeps its bytes. **Set target** changes the `<target>` element alone, also on a thread around the
  whole diagram. Each refusal leaves the document byte for byte with its shipped text.
- **C2**: `test/session/`, the file changes on disk and the document does not: an element that moved is still found;
  one whose id changed and whose text did not is posted with its new name; one that is deleted is posted "Target
  not found"; when the first text comes back, it is found again. A missing file, a refused one and one over the
  budget give "Target not found", no orphan and no error; a missing file that appears gives the element.
- **C3**: `test/session/`, the file changes while the box is open: an element that moved is saved at its new place,
  also when the block moved in the document too; a changed text, id or end writes nothing, keeps the typed text and
  shows the shipped alert. The same after a reload of the page (REVIEW-085).
- **C4**: rank, on the page and in the host, with the same result for each case: a file before, between and after
  diagrams of the document; a file of another kind; a refused file, by each form; an empty directive; an included
  diagram. Each case is taken between the markers and before the start marker.
- **C5**: Chromium, every cell of the table of "A click on a diagram drawn from a `.mmd` file", and the edit mode
  lines under it: each click does the one thing stated, and the file opens or does not. The row "no comment offered"
  is taken in its three states (a preview that cannot write, a comment box open, a save in flight), each with a plain
  and a Ctrl or Cmd click on a highlight; the box inside a highlighted group is taken in one of them. The two click
  tests of another kind, `excalidrawClick.test.ts` and `drawioClick.test.ts`, pass unchanged, and
  `test/page/diagramFileClick.test.ts` keeps its cases. The test of `test/page/diagramPickInChromium.test.ts` that
  expects nothing on a diagram file changes; the PR says why for it and for any other changed assertion.
- **C6**: the two walks of `StRS-MDOKFSTUDIO-DIAG-007#S3` that CR-704 adds, in `test/walks/diagrams.test.ts` and
  `test/integration/acceptance/diagrams.acceptance.ts`. They are not on `main` at `f341e193`, and are read at the
  head under test. Both click the centre of `flow.mmd`, `A[Client] --> B[Server]`, where the arrow is: that click now
  picks the arrow. Their click that opens the file moves beside every element, and both cover the new case: a click
  on an element shows **Comment** and the file does not open.
- **C7**: Chromium, every case of "Still not offered" that concerns a file shows no outline and no button: another
  Mermaid type in a `.mmd` file, 501 arrows (500 do offer), a file of another kind, a `.mmd` file named by an
  included document, a file whose diagram fails to draw. The Markdown copy and the HTML export hold no overlay.
- **C8**: real VS Code (`test/integration/realInput/`, called from its `run.ts`): with the mouse, a box of a
  flowchart in a `.mmd` file is commented; the file does not open and keeps its bytes; the document holds the
  target; one undo removes it; an edit of the file moves the highlight, and the deletion of the element shows the
  badge. `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C9**: visual, light and dark: a highlighted and a picked element in a `.mmd` file. The pictures are in the PR,
  next to those of the same diagram written in the document, which they must match in look.
- **C10**: threads on diagrams written in the document still find their element: the tests of CR-696, CR-698, CR-728
  and `diagram-elements` pass. Only an assertion on the rank or on a refused diagram file may change, and the PR
  says why.
- **C11**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass, and `docs/cfm/0.1/` has no change.
- **C12**: `just requirements-lint` passes, no authored text of `StRS-MDOKFSTUDIO-REVIEW-002` changed against the
  base branch, and each changed SwRS has its source and test markers.
- **C13**: C1 to C3 give the same results in the three places of "Where it reads": in the Node worker, in the web
  worker with its file queries answered by the host, and on the host without a worker. With a worker running, the
  host makes no whole-document parse to list or to plan a thread on a `.mmd` file, and none at a file save for a text
  whose threads were just listed and that needs no repair.
- **C14**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

None open. The two questions of the first version are answered by M1 and M2.
