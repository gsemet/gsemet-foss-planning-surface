# Edit the text of a diagram kept in a .mmd file from the preview

## Goal

In reading mode, a reader double-clicks a box, or an arrow that has a label, of a Mermaid diagram that
the document shows from a `.mmd` file. A field opens over the element with its text. Enter writes the new
text in the `.mmd` file, and the drawing shows it. Today this works only on a diagram written in the
document: on a `.mmd` diagram no field opens, and the reader has to open the file and find the label.

Release 1.19.0 shipped the edit for diagrams written in the document (CR-753, requirement
`SwRS-MDOKFSTUDIO-EDIT-142`) and left `.mmd` files for a change of their own. This is that change.

## Decisions of the answers

| Answer | What it means here |
| --- | --- |
| No grill question | No product choice was made for this change. This specification makes none: see the questions at its end. |
| Destination: the running batch batch-16 | The change is made in batch-16, after release 1.19.0 (`e1b587186` on `main`). |
| Behaviour follows what the shipped product already does elsewhere | The gesture, the field, the texts accepted and the refusals are those of `EDIT-142`. The file is read under the rules the preview already applies to it. |
| A point that needs a product decision is an open question | Questions Q1 to Q6. The text below says "open, Q…" wherever the outcome depends on one. |

## What exists today

- `src/page/modules/diagramTextEdit.ts` opens the field. It skips a file because `DiagramHits.source`
  (`src/page/modules/diagramHit.ts`) returns nothing for a diagram with `data-diagram-file`.
- `src/core/comments/diagramTextEdit.ts` (`planDiagramText`) rewrites one label and checks that the diagram
  keeps its elements. It refuses a picked diagram that comes from a file as out of date.
- `src/session/features/diagramTextEdits.ts` applies the plan to the previewed document, as one undo step.
- Comments on the elements of a `.mmd` diagram shipped with CR-732. The page already finds these elements,
  and the host already finds the file from the document and reads it under the include rules
  (`src/core/comments/diagramFileElements.ts`, `diagramPassage.ts`). Comments never write the file.
- The preview draws the file from the disk (`readBoundedText` in `src/core/security/resource-policy.ts`).
  A change that is only in an unsaved editor is not drawn.
- Every edit made from the preview today writes the previewed document. None writes another document.
- A plain click on a `.mmd` drawing opens the file where no element takes the click. This is so
  everywhere on the drawing when comments are hidden or turned off (`SwRS-MDOKFSTUDIO-DIAG-036`).

## What changes

### Which diagrams

The diagram is a `.mmd` file named by the previewed document itself, in any form that draws it today: a
`{mermaid}` directive with a path, an image link alone in its paragraph, or the picture of a `{figure}` or
`{image}` directive. The diagram types and the elements are those of `EDIT-142`: flowchart, sequence,
class, state and entity relationship diagrams; boxes, and arrows that have a label.

Still no field on:

- every other case of `EDIT-142` S4 (edit mode, a busy page, a group, an arrow without a label, a label
  over several lines, the old side of a comparison card, and the rest of that table);
- a diagram in included content, a `.mmd` file named by an included document among them;
- a diagram file of another kind, such as `.puml`.

### In the preview

- The field, its keys, its place over the element and its refusals are those of `EDIT-142` S1 and S2. No
  button is added and a single click does what it does today.
- The first click of a double-click on an element, with comments shown, picks the element or opens its
  thread; the field then replaces either, as today. With comments hidden or off, that first click opens
  the file today: open, Q4.
- A click beside every element, and Ctrl or Cmd click anywhere, still open the file.
- The field stays over its element on scroll and on a new render, as today. If the text of the file
  changes under the open field, the save is refused as out of date.
- After a write, no field opens on a diagram of that file until the page shows the new text. The existing
  rule waits for a later revision of the Markdown document, which a write of the `.mmd` does not move: for a
  file, the page waits for the drawing of the new file text.
- A file shown several times in the document is drawn again in each place, by the existing refresh.

### The message and the checks of the host

- The page sends the existing `previewDiagramTextEdit` message: lines, target and text. It sends neither a
  path nor the text of the file. The protocol, its limits and its mode gate (`reading-write`) are unchanged.
- The host finds the path from the current text of the document, at the lines and rank of the target. It
  resolves and reads the file under the include rules that the drawing uses: workspace limit, restricted
  reads, size limit. A file those rules refuse is never written.
- The host checks that the file still holds the text the page was drawn from, and that the element is at
  its positions in that text. If not, nothing is written.
- `planDiagramText` keeps its one rewrite and its one structure check for both cases; the file case gives it
  the text of the file as the diagram source.

### The write

- Only the label changes in the `.mmd` file. Its line endings, its byte order mark if it has one, and its
  frontmatter, directives and comments are kept.
- The write goes through the document store of the host (`src/host-api/documentStore.ts`), as every edit
  from the preview does, as its own undo step in the history of the `.mmd` file.
- Whether the file is then saved or left unsaved is open, Q1. What happens when the file already has
  unsaved changes is open, Q2.
- Whether the stored targets of the threads on the element are updated in the Markdown document is open, Q3.

### Refusals

The reason shows beside the field, which keeps the typed text. Nothing is written in either file.

| State at the save | Message |
| --- | --- |
| the text is empty or only spaces | "The text cannot be empty." |
| the document or the file changed, the file is gone or no longer readable, or the element is no longer at its positions | "The preview is out of date. Try again once it has refreshed." |
| a Markdown edit of a block is open | "Save or cancel the open Markdown edit before editing a diagram text." |
| the new text would change the diagram, or would not be drawn as typed | "This text cannot be written without changing the diagram. Nothing was changed." |
| VS Code did not apply the edit | "VS Code could not apply the diagram edit.", or the existing reason of a read-only file |
| the `.mmd` file has unsaved changes | open, Q2 |

### Requirements

- A new SwRS in scope `editing`, created with `okfreq new`, states the edit of a `.mmd` diagram: the forms
  covered, the write, what is kept in the file, the refusals, and the outcomes of Q1 to Q6.
- `SwRS-MDOKFSTUDIO-EDIT-142`: the S4 row "a diagram kept in a `.mmd` file, included content, the old side of
  a comparison card" loses its first case and points to the new requirement.
- `SwRS-MDOKFSTUDIO-DIAG-036`: S3 states what a double-click on an element does, per Q4.
- `SwRS-MDOKFSTUDIO-REVIEW-091` keeps its rule: a comment never writes the diagram file.
- Markers, `just requirements-update` and a dated entry in `requirements/tiers/log.md`, as for any change.

### Documentation

- `docs/user/mermaid.md`: "Edit a text in the drawing" covers a diagram of a `.mmd` file, says where the text
  is written and how to take it back (Q1, Q3, Q6), and drops `.mmd` from the list of cases without a field.
  "Clicks" mentions the double-click.
- `CHANGELOG.md`, under `## Unreleased`: one `feat:` line.
- The writing skill and the CFM specification are unchanged: no rendered syntax changes.

## Out of scope

- PlantUML, Excalidraw, draw.io and chart files; diagrams in included content.
- Any edit other than the text of a label: adding, removing or moving elements, and the visual Mermaid
  editor of the backlog.
- Drawing the unsaved text of a `.mmd` file in the preview, unless the answer to Q1 asks for it.
- Updating the threads of other Markdown documents that show the same file.
- A new button, command, setting or keyboard way to open the field.
- A feature clip: the answers ask for none.

## Evidence

Tests read the `.mmd` file they guard from where the edit wrote it, not from a copy. Each test of a new
behaviour fails on the code before the change.

- **C1**: In Chromium, a double-click on a box and on a labelled arrow of a `.mmd` diagram opens the field with
  the drawn label, for each of the three forms. `test/page/diagramTextEditInChromium.test.ts` asserts today
  that "a .mmd box" has no field (test "CR 753 C5"). That test runs on the web host, so its assertion changes or
  stays according to Q5; if it changes, the pull request says why.
- **C2**: A save changes only the label in the file. Bytes are compared for a file with LF, with CRLF, and with
  a byte order mark, and for a file with frontmatter and comments
  (`test/core/comments/diagramTextEdit.test.ts`, `test/session/diagramTextEdit.test.ts`).
- **C3**: Every row of the refusal table gives its message and leaves both files byte for byte, in
  `test/session/diagramTextEdit.test.ts`; the file changed between the drawing and the save is one case.
- **C4**: A file outside what the include rules allow is never written, with restricted reads on and off.
- **C5**: No field opens on a `.mmd` diagram in included content, on the old side of a comparison card, in edit
  mode, in a read-only Studio, or on a `.puml` diagram.
- **C6**: After a write, no field opens on that file's diagrams until the new text is drawn, then it opens with
  the new text. A file shown twice shows the new text in both places.
- **C7**: A click beside every element and a Ctrl or Cmd click still open the file; a single click on an element
  still picks it or opens its thread (`test/page/diagramFileClick.test.ts` and the existing pick tests pass).
- **C8**: In a real VS Code window, a double-click on a box of `flow.mmd`, a typed text and Enter write the
  file, and the preview draws the new text once the file is saved (by the edit or by the reader, per Q1). Undo
  in the file brings back its first text, with `flow.mmd` open in an editor before the edit and with it closed
  (`test/integration/realInput/diagramTextEdit.ts`). The heavy CI jobs run on the branch.
- **C9**: The edit of a diagram written in the document is unchanged: the existing tests of `EDIT-142` pass with
  no changed assertion other than the one named in C1.
- **C10**: The host matrix below is tested on each host, one case per line. No setting has a default that changes
  the edit, except `preview.showComments`, which has its own lines.

| Host | Comments | Double-click on an element of a `.mmd` diagram |
| --- | --- | --- |
| VS Code | shown (default) | the field opens, the file is written |
| VS Code | hidden, or `preview.showComments` off | open, Q4 |
| Web application (embedded Studio) | any | open, Q5 |
| Copilot canvas | any | open, Q5 |

- **C11**: `just requirements-lint` passes with the new requirement, and `just check` passes on the rebased head.

## Questions for the Site Manager

Each suggestion is the Spec-writer's view, not a decision.

- **Q1. Is the `.mmd` file saved by the edit, or left unsaved?** The preview draws the file from the disk.
  Left unsaved, as edits of the Markdown document are, the drawing would keep the old text until the reader
  saves a file that may not even be open. Suggested: save it at once.
- **Q2. What if the `.mmd` file already has unsaved changes in an editor?** The drawing does not show them, and
  saving would also save work the reader has not finished. Suggested: refuse, with a message such as "Save or
  revert the changes of flow.mmd before editing its text here."
- **Q3. Are the threads on the element updated in the Markdown document?** In a fence, one undo takes back the
  text and the threads together. Here they are in two files, so one undo cannot, and the second write can fail
  after the first. Left alone, a thread is found again by the existing rules, but one on a relabelled arrow
  among several between the same two ends can lose its place. Suggested: update them, as a separate undo step
  in the document, which stays unsaved; if that second write fails, keep the text and say so.
- **Q4. With comments hidden or off, what does a double-click do?** The first click opens the file today, before
  the second one arrives. Either every single click on an element waits for a possible second one, or no field
  opens there and the file opens as today. Suggested: no field in that case, so that a click stays immediate.
- **Q5. Does the edit exist outside VS Code?** In the embedded web Studio, files other than the document are
  read-only. The Copilot canvas saves only the selected document. Suggested: VS Code only, with no field on the
  other two.
- **Q6. Where does the reader undo the edit?** Undo from the Markdown document does not reach the `.mmd` file:
  the reader opens that file and undoes there, then saves. Whether VS Code still offers that undo when the file
  was not open at the time of the edit was not checked; C8 tests it. Suggested: accept this and say it in the
  user guide.
