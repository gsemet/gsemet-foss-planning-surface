# Comment an element of a PlantUML diagram kept in a .puml file

Short name: `puml-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order, each change stacked on the one before:

1. `comment-an-element-of-the-other-diagram-` (`diagram-elements`), "the Mermaid types change", itself after CR-717
   (Mermaid 13).
2. `comment-an-element-of-a-mermaid-diagram-` (`mmd-elements`), **"the `.mmd` change"**. It makes the elements of a
   diagram kept in a file work, for Mermaid files only. It also comes after CR-728
   (`comment-threads-off-the-host-thread`), which moves the listing and planning of comments to the render worker.
3. `comment-an-element-of-a-plantuml-box-and` (`plantuml-elements`), **"the PlantUML change"**. It reads the elements
   of a PlantUML diagram written in the document and ties the drawing to them. Its work may start on the branch of the
   Mermaid types change; it is then rebased onto the branch of the `.mmd` change.
4. This change. **Its base is the branch of the PlantUML change, once that branch is rebased onto the one of the `.mmd`
   change**: the base then holds both.

CR-724 (`tool-chain-minor-points`) edits `src/core/render/plantUmlIncludes.ts`: the include forms that count here are
those of that file at the head under test.

Code read at `origin/main` `f341e193`, before all of them. What they deliver is taken from their grills and
specifications, not from their code: **read that code first**, and use its names where this text differs.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`.

## Goal

A PlantUML diagram can be written in the Markdown document, or kept in its own `.puml` file that the document shows.
On the base, a reviewer can comment one element of a PlantUML diagram written in the document, and one element of a
Mermaid diagram kept in a `.mmd` file. On a `.puml` file, only the whole diagram can be commented.

After this change, the reviewer points at a box, an arrow or a group of a diagram drawn from a `.puml` file, clicks
it, presses **Comment** and saves, exactly as on the two others. The thread is stored in the Markdown document. The
`.puml` file is never written. A click beside the elements still opens the file.

## Decisions

Q numbers are the answers `diagram-elements-Q…`, P numbers `plantuml-elements-Q…`, M numbers `mmd-elements-Q…`.
Advisor-A and advisor-B are the two decisions of 2026-12-28 made by the advisor the owner named for this subject.

**What this change delivers**

1. P6: `.puml` files are a change of their own, stacked on the PlantUML change and on the `.mmd` change. It ships in
   1.19.0, as they do.
2. Q1, Q2: the elements of PlantUML diagrams can be commented, those of a diagram kept in its own file included.
3. Q3: six types: sequence, class, state, component, use case, deployment. Every other type keeps the comment on the
   whole diagram.
4. Q4, Q16: both engines ship in 1.19.0, which waits for Mermaid 13, then for these changes.
5. Q9, Q17, advisor-B: stacked changes, in the order given above: Mermaid types, `.mmd` files, PlantUML in the
   document, `.puml` files. M1: CR-728 goes before the `.mmd` change, so before this one.

**The file**

6. Q10: in reading mode, a click on an element of a diagram file picks it. A click beside every element, or a Ctrl or
   Cmd click, opens the file.
7. M2: a plain click on a highlighted element opens its thread, also when no new comment can be offered. A Ctrl or
   Cmd click opens the file.
8. Q13: a diagram file counts in the rank, also when it cannot be read.

**What is an element.** The PlantUML change applies these; they hold unchanged in a file.

9. Q5, Q6: `alt`, `loop` and `opt` blocks and notes are not targets. The messages inside a block are. Groups are
   frames such as `box`, `package`, `namespace` and a composite state.
10. Q13: the stored text of an arrow is its label, else its link; the one of a box is its label, else its id.
11. Q11: a reworded message among several between the same two ends is "Target not found".
12. P2: a message from or to the outside is pickable, the outside sign stored as its end; `return` is not.
    `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>` and ports are not pickable, the arrows to them are. Object
    diagrams keep the comment on the whole diagram. A sequence `box` frame that cannot be tied to its source is not
    pickable: the PlantUML change settles this, and the result is the same in a file.
13. Q18: the interface circle of `bar ()-- foo` is not pickable, its link is.
14. P8: a `diamond` of a class diagram, the outer frame of `namespace N.sub`, and a relation cut by an association
    class, with the association, are not pickable.
15. A diagram with more than 500 arrows offers no element, whatever its type.

**Includes and macros**

16. Q7: an element that is not written in the diagram's own source is not pickable; the comment goes on the whole
    diagram. **Here the diagram's own source is the `.puml` file the document names.** A file that it includes is not.
17. P1: a box that an include defines and that the diagram also names is not pickable. The other boxes and the arrow
    are. There are two exceptions, P7 and P4.
18. P7, advisor-A: a box that the diagram **declares, or first names, before the include** is pickable even when the
    include also writes it, unless the included file holds it on the same line number. **Order counts**: `class Foo`
    written after an include that already made `Foo` is not pickable (P1).
19. P4: with a JAR of the user's own and an `!include`, a box from the included file may be pickable. The comment
    lands on the box of that name.

**The JAR**

20. P3: no check with a real PlantUML JAR. Only the built-in engine is proven; this specification and the
    documentation say so. Nothing is downloaded.
21. P5: elements stay offered on a JAR's drawing. The risk that a click lands on a neighbouring element (a line count
    off by one) is accepted, and written in the user documentation.

**The approved requirement**

22. Q8, Q12, Q14: the PlantUML change writes the wording the owner approved, "a Mermaid or PlantUML box-and-arrow
    diagram", in `StRS-MDOKFSTUDIO-REVIEW-002`. It covers a diagram in a file, so this change alters no authored text
    of it.

## What a `.puml` file adds

The base has the reader, the tie and the file machinery. These facts are new when they meet.

- **Forms.** The file is drawn by `{uml} path`, `{plantuml} path` without a body, an image link alone in its
  paragraph, and the picture of `{figure}` or `{image}`. `.puml` is the only extension (`diagramKinds.ts`).
- **Lines above `@startuml`.** A file often starts with comments, `skinparam` lines or blank lines. The engine counts
  `data-source-line` from 0 at the first line of the text it is given, not at `@startuml`: with three lines above
  `@startuml`, a class on the line after it is drawn with line 4. Free text above `@startuml` counts too. A `!define`
  written there is not applied: `class NAME` stays a class named `NAME`.
- **Several diagrams in one file.** Only the first page of the first `@startuml` block is drawn. A message after
  `newpage` leaves an empty `g.message` in the drawing, with its line.
- **The text is trimmed for the engine, not for the thread.** The page gives the engine the trimmed text
  (`plantumlDiagram.ts`), and so does the host for a JAR (`collectSources` in `plantUmlRenderer.ts`). Stored positions
  count in the whole file, as its "Diagram source" panel shows it, from its first line. Blank lines at the top of the
  file make the two differ.
- **Byte order mark and line endings.** The host keeps a byte order mark in the text of the file
  (`resource-policy.ts`), and `trim()` removes it. A Windows file has CRLF. Neither may move a line or a column, nor
  enter the stored text.
- **Includes start from the file.** With the built-in engine, an `!include` at the top level of a `.puml` file is read
  next to that file, not next to the document (`data-plantuml-base`). Two files with the same text in two folders can
  then draw two different diagrams.
- **With a JAR**, the program gets the text on its input and runs in the workspace folder (`renderSource`), so it
  looks for includes from there. This change does not alter that.
- **An included file that changes** makes the page draw again without a new render (`notifyIncludesChanged` in
  `src/session/features/plantUml.ts`). A change of the `.puml` file itself is a new render.

"Lines above `@startuml`" and "Several diagrams in one file" were probed on 2026-12-28 with the built-in engine,
`@plantuml/core` 1.2026.10, in Chromium; the others are read in the code. The tests of "Evidence" prove them on the
version locked at the head.

## What changes, by area

### Host and worker (`src/core/comments/`, `src/session/`)

- The checks the `.mmd` change leaves on Mermaid files accept a `.puml` file: listing the threads, checking that a new
  comment stands on its element, planning **Set target**, and following an element when the file changed while the
  box was open.
- The reader is the one of the PlantUML change, given the text of the file. It lists nothing for what stands above
  the first `@startuml`, after its end, or on a later page.
- The file is read by the machinery of the `.mmd` change and in no other way: under the rules of the render (allowed
  folders, size, include budget), in the Node worker, through the file queries of the web worker, or on the host
  without a worker. A kept result depends on the text of the file, or on its refusal.
- **No included file is read to list or plan a comment**, and none of its elements is ever listed. The rule on
  included texts (P1, P7) stays in the page, where the engine receives them.
- The stored form is unchanged: the markers go around the top-level block that names the file, and the `<target>`
  gets no new attribute. For `Alice -> Bob : Hello` on line 4 of `flow.puml`:

  ```text
  <target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="4:14" end="4:20">
  : Hello
  </target>
  ```

- The outcomes when the file changes are those of the `.mmd` change:
  - an element that moved is found at its new place;
  - an element that is gone, or a file that is missing or refused, gives "Target not found", with no orphan and no
    error;
  - while the comment box is open, a moved element is followed, and a changed one writes nothing, keeps the typed text
    and shows the shipped alert with **Select again**.

### Page (`src/page/modules/`)

- The check that lets only a Mermaid file offer elements accepts a `.puml` file: `DIAGRAM` in `diagramElements.ts` and
  the kind check of `read` in `diagramHit.ts`, as the base leaves them.
- **Lines.** The tie compares the line of the drawing with the line in the file. The shift is the number of lines that
  `trim()` removes at the top. The rule the PlantUML change has for a fence is used, not written twice.
- **Included texts.** The PlantUML change keeps with each drawing the texts the engine was given. For a file, they are
  those found next to the file: two diagrams with the same text and two bases never share them. The key of the kept
  drawings already holds the base (`plantumlDiagram.ts`).
- **An included file that changes**: the new drawing is tied again from the new included texts. An element that can no
  longer be tied loses its highlight and shows the shipped badge (REVIEW-090); it is back when the tie is.
- **`diagramPick.ts`**: the click table of the `.mmd` change applies to a `.puml` diagram. In reading mode, with "no
  comment offered" for a preview that cannot write, a comment box already open or a save in flight:

  | Click | On an element without a thread | On an element with a thread | Beside every element |
  | --- | --- | --- | --- |
  | plain, comments offered | picks it; the file does not open | opens its thread; the file does not open | opens the file |
  | Ctrl or Cmd | opens the file | opens the file | opens the file |
  | plain, comments hidden or turned off | opens the file | opens the file (no highlight shows) | opens the file |
  | plain, no comment offered | opens the file | on its highlight, opens its thread; the file does not open | opens the file |

  In edit mode, a plain click opens the source editor of the block, a Ctrl or Cmd click on the drawing opens the
  file, and a saved highlight opens its thread. A click on a note, on `[*]` or on an `alt` frame is a click beside
  every element, unless an element or a group is under it.
- The outline, the priority order, the 6-pixel reach, **Comment**, **Set target**, the badge and every text are
  unchanged. No new message is added.
- Size limit of 800 lines per file: `commentCompose.ts` (792), `commentThreads.ts` (788) and
  `src/session/features/comments.ts` (762) get no new behaviour, and the size baseline does not grow.

### A JAR of the user's own

With `markdownOkfSchemaStudio.plantuml.useJar`, the JAR of `plantuml.jarPath` or the `plantuml` command draws the file,
in a trusted workspace. The rules are those of the PlantUML change, unchanged for a file:

- a drawing that carries the element information offers its elements; one that does not offers only the comment on the
  whole diagram, and a stored thread shows its badge and is not changed;
- the included texts do not reach the page, so only the name and the line are compared (P4);
- nothing is checked with a real JAR (P3), and the risk of P5 is the same.

### Still not offered

- Every other PlantUML type in a `.puml` file, object diagrams included, and a diagram with more than 500 arrows.
- Files of the other kinds: draw.io, Excalidraw, charts.
- Included content: a `.puml` file named by an included document, and what a `.puml` file includes (apart from P4).
- The old side of a comparison, edit mode, a preview that cannot write, a file that is refused, and a diagram that
  failed to draw, the error pictures of the engine and a refused `!include` among them.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved): no authored text changes (decision 22).
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed, not approved), path S3, step 1: the case the `.mmd` change adds for an
  element of a Mermaid file also names a PlantUML file. Its use case diagram stays in agreement.
- **DIAG-036**: the same, in its normative sentence, its `description`, S1, and the sentence on the kinds of diagram
  read from a file.
- **REVIEW-087 to REVIEW-092**: each place where the base says that only a Mermaid file has elements, or that a
  PlantUML diagram is written in the document. REVIEW-088 also gets the lines above `@startuml`, the several blocks and
  the includes read next to the file, unless an SwRS of the PlantUML change fits better.
- **REVIEW-084 and -085**: only where the base names the Mermaid file.
- A new SwRS is made with `okfreq new` only where none of these fits.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`, section "An element of a diagram": the sentences that keep a target in a diagram file to
  Mermaid name PlantUML too, and one says that the files a diagram file includes are not its source. The list of
  what 0.2 does not define stays true. The version stays "0.2, draft"; `docs/cfm/0.1/` does not change.
- `docs/user/plantuml.md`: the sentence "a click opens the file" says what a click on an element does. The
  part on `useJar` covers a `.puml` file: comments on an element are proven with the built-in engine only, and with a
  JAR a click can land on a neighbouring element.
- `docs/user/review-comments.md`: "Pick an element and comment it" and "What the file holds" name `.puml` files; where
  the positions count; only the first diagram of the file; what the file includes is not pickable.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the "Review threads" sentence of `SKILL.md`, and
  `references/examples.md` where the base names the `.mmd` file alone.
- `skills/review/SKILL.md`: the paragraph on `<target kind="diagram">`. The skill is at its limit of 160 lines: reword,
  do not extend.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- What an element is, how it is read and how it is tied (the PlantUML change), and how a diagram file is read, counted
  and followed (the `.mmd` change), apart from what a `.puml` file needs.
- Elements of an included file or of a macro, and commenting inside an included file.
- The second diagram or page of a file, and other extensions than `.puml`.
- Writing in a `.puml` file, or showing threads when that file is opened alone.
- Where a JAR looks for includes, the include check of `plantUmlIncludes.ts` (CR-724), sending the included texts to
  the page when a JAR draws.
- Downloading, running or shipping a real PlantUML JAR (P3).
- draw.io, Excalidraw, charts, any change to Mermaid; several elements in one thread; picking in edit mode or with the
  keyboard; a new CFM version; a feature clip.

## Evidence

A check that guards a shipped file reads that file at the head under test, not a copy. "Chromium" is the real page
bundle and the real built-in engine in the headless browser of `test/page/`.

- **C1**: `test/session/`, for each form (`{uml}`, `{plantuml}`, image link, `{figure}` and `{image}`), and for each of
  the six types by one form at least: the create writes the markers and the thread block in the Markdown document
  only, one undo removes them, and the `.puml` file keeps its bytes. **Set target** changes the `<target>` element
  alone, also on a thread around the whole diagram.
- **C2**: `test/session/`, the file changes on disk and the document does not: a moved element is found at its new
  place; a deleted one is posted "Target not found"; when the first text comes back, it is found again. A missing, a
  refused and an over-budget file give "Target not found", no orphan and no error.
- **C3**: `test/session/`, the file changes while the box is open: a moved element is saved at its new place, also when
  the block moved in the document too; a changed text, id or end writes nothing, keeps the typed text and shows the
  shipped alert.
- **C4**: rank, with the same result on the page and in the host: PlantUML and Mermaid diagrams, written and in files,
  a refused `.puml` file, and the same `.puml` file shown twice, mixed between two markers.
- **C5**: Chromium, for each of the six types in a `.puml` file: a box, an arrow and a group are outlined, picked,
  commented and highlighted once saved, each on the element the source names. The group of a sequence is its `box`
  frame, unless the PlantUML change found that it cannot be tied: it then offers nothing.
- **C6**: Chromium and `test/core/comments/`, the lines of a file: blank lines at the top; comments, `skinparam`, free
  text and a `!define` above `@startuml`; a byte order mark; CRLF; no `@startuml` at all. In each, a box and an arrow
  are picked, the stored positions are those of the file, and the stored text holds no carriage return. A file with
  two `@startuml` blocks, and one with `newpage`: the first diagram offers its elements, and an element with the same
  name in the second one is never the place stored.
- **C7**: Chromium, the include is next to the `.puml` file, in another folder than the document. A file of the same
  name next to the document holds something else and must not be used.
  - The file holds `!include inc.puml` on line 2 and `Foo --> Bar` on line 3, and `class Foo` is on line 3 of
    `inc.puml`: `Foo` offers nothing, `Bar` and the arrow are picked (P1).
  - The file declares `class Foo` before the include, on another line number than in `inc.puml`: `Foo` is picked. On
    the same line number, it offers nothing (P7). The two results are the same when the file only names `Foo` before
    the include (`Foo --> Bar`).
  - The file declares `class Foo` after the include: `Foo` offers nothing, whatever its line number in `inc.puml`
    (P1, advisor-A).
  - What a macro brings offers nothing, for a macro of the file and for one of the included file.
- **C8**: Chromium, two `.puml` files with the same text in two folders, each with its own `inc.puml`, on one page: in
  one the included file makes `Foo`, in the other it does not. `Foo` is picked in the second only.
- **C9**: Chromium and `test/session/`, an included file changes on disk: the page draws again, a thread on `Foo` loses
  its highlight and shows its badge when the include now makes `Foo`, and gets it back when the first text comes back.
  Neither the document nor a `.puml` file is written.
- **C10**: Chromium, every cell of the click table above and the edit mode lines under it, on a `.puml` diagram: each
  click does the one thing stated, and the file opens or does not. The row "no comment offered" is taken in its three
  states. A click on a note, on an `alt` frame and on `[*]`, with no element under it, opens the file.
  `test/page/diagramFileClick.test.ts` keeps its cases.
- **C11**: who draws the file:

  | Settings and host | Drawn by | Check |
  | --- | --- | --- |
  | default, trusted workspace | the built-in engine | C1 to C10, C12 to C16 |
  | default, Restricted Mode | the built-in engine | Chromium: a file in the document's folder offers its elements; an include outside that folder is refused, the diagram fails to draw and offers nothing |
  | `useJar` on, host that cannot start programs | the built-in engine | `test/session/`: the engine is the built-in one, and a create on a `.puml` file is saved |
  | `useJar` on, `jarPath` set | a real JAR | **not checked** (P3); the PR and the user documentation say so |
  | `useJar` on, no `jarPath` | a real `plantuml` command | **not checked** (P3), the same |
  | `useJar` on, a test program in the place of the JAR, then of the command, whose SVG has the element information (a prepared drawing of the built-in engine) | the test program | Chromium: a box, an arrow and a group are picked on the right element, with blank lines at the top of the file too; with the file of C7, first case, `Foo` is picked and stored at its first mention in the `.puml` file (P4) |
  | the same, whose SVG has no element information | the test program | Chromium: no outline, no button; the comment on the whole diagram works; a stored thread shows its badge and its bytes do not change |
  | `useJar` on, Restricted Mode | nothing | Chromium: no outline, no button, a stored thread is not changed |

- **C12**: Chromium, each case of "Still not offered" shows no outline and no button: an object diagram, a mind map
  and 501 arrows (500 do offer) in a `.puml` file, an error picture, a refused file, a `.puml` file named by an included
  document, a draw.io, an Excalidraw and a chart file. The Markdown copy and the HTML export hold no overlay.
- **C13**: real VS Code (`test/integration/realInput/`, called from its `run.ts`), built-in engine: with the mouse, a
  box of a `.puml` file is commented; the file does not open and keeps its bytes; the document holds the target; one
  undo removes it; an edit of the file moves the highlight.
  `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C14**: the path S3 of `StRS-MDOKFSTUDIO-DIAG-007` is walked with a `.puml` file too, where the walks of CR-704 are
  (`test/walks/diagrams.test.ts`, `test/integration/acceptance/diagrams.acceptance.ts`; not on `main` at `f341e193`,
  read at the head under test): a click on an element shows **Comment** and the file stays closed, a click beside every
  element opens the file.
- **C15**: visual, light and dark: a highlighted and a picked element in a `.puml` file. The pictures are in the PR,
  next to those of the same diagram written in the document, which they must match in look.
- **C16**: C1 to C3 give the same results in the Node worker, in the web worker with its file queries answered by the
  host, and on the host without a worker. A test shows that no included file is read to list or to plan a thread.
- **C17**: the tests of the PlantUML change, of the `.mmd` change, and of what they stand on pass. Only an assertion
  that a `.puml` file offers nothing may change, and the PR says why for each.
- **C18**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass, and `docs/cfm/0.1/` has no change.
- **C19**: `just requirements-lint` passes, no authored text of `StRS-MDOKFSTUDIO-REVIEW-002` changed against the
  base, and each changed SwRS has its source and test markers.
- **C20**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

None open. The question of the first version, which branch is the base, is answered by advisor-B.
