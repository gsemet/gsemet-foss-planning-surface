# Edit the text of a Mermaid box or arrow label from the preview

## Goal

A reader of the preview can already click a box or an arrow of a Mermaid diagram and comment on it.
With this change they can also correct its text there, without looking for it in the source: pick the
element, edit its text in place, and the diagram is redrawn with the new text. The edit changes text
only. A structural change (split a box, add an arrow) stays a comment for an agent.

A short clip shows both ways on one diagram. The change ships in release 1.19.0, in batch-16.

Points marked **Qn** are open: see "Questions for the Chief of Staff". Nothing below decides them.

## Decisions kept from the answers

| Decision | Where it is applied |
| --- | --- |
| In release 1.19.0, in batch-16 | Goal |
| Mermaid only | "What can be edited" |
| Boxes and arrow labels | "What can be edited" |
| Text only: the direct edit never changes the structure | "The write" |
| Diagram types: those where an element can already be picked to comment it | "What can be edited" |
| The clip shows the agent carrying out the structural change, then a direct edit of another element, all without leaving the Markdown editor | "The clip" |
| The clip's order: a loaded but readable diagram; a comment asking to split a box in two, carried out by the agent; a direct text edit | "The clip" |
| The clip follows `docs/demo-video/guidelines/feature-clip-process.guidelines.md` | "The clip" |

## What exists today

- `src/page/modules/diagramPick.ts` handles the pointer on a drawn diagram, in reading mode only. A
  click picks the element, outlines it and shows **Comment**; a click on an element that has a thread
  opens the thread. It is installed in `src/page/runtime.ts` only when comments are enabled.
- `src/page/modules/diagramHit.ts` ties a point of the drawing to an element of the source;
  `spotRect` gives its place in the window.
- `src/core/comments/readDiagram.ts` lists the elements of a source, with one lister per type
  (`flowchartSource.ts`, `sequenceSource.ts`, `classSource.ts`, `stateSource.ts`, `erSource.ts`). The
  `text` of a `DiagramElement` includes syntax: `[Review]`, `-->|yes|`, `as Alice`, `: Waiting`. For a
  box with no written label, it is the id.
- `src/core/comments/diagramPassage.ts` finds a diagram's source in the document, with its indent and
  quote marks, and converts positions to offsets.
- `src/session/features/sourceEdits.ts` applies the small edits the page asks for in reading mode
  (`previewCheckboxToggle`), each as one undo step.

## What changes

### What can be edited

- The types whose elements can be picked today: `flowchart`, `graph`, `flowchart-elk`,
  `sequenceDiagram`, `classDiagram`, `classDiagram-v2`, `stateDiagram`, `stateDiagram-v2` and
  `erDiagram`. The other limits of a pick stay (no element beyond 500 arrows, none in included content
  or on the old side of a comparison).
- A **box**: its drawn label. Its id is never changed. A box drawn with its id because no label is
  written: **Q2**.
- An **arrow**: its label, in both flowchart forms (`-->|yes|` and `-- yes -->`), and the text after
  the colon in the other types. An arrow with no label has no text to edit: only **Comment** is offered.
- Groups (subgraph, namespace, composite state, sequence `box`) keep **Comment** only. Class members,
  entity attributes, notes and titles are not editable, and other diagram kinds are unchanged.

### In the preview

- Picking and commenting work as they do now, on every element. For an editable element the pick also
  leads to editing its text. The gesture is **Q1**.
- The editor is a text field placed over the element, following it on scroll and zoom as the outline
  does. It opens focused, holding the label without its syntax (no brackets, bars, colon, `as` or
  surrounding quotes).
- Enter saves and Escape cancels with nothing written. An unchanged text writes nothing. A press
  outside, an empty text and line breaks are **Q3**.
- While the field is open or its save is in flight, no other element is picked and no comment box
  opens. A Studio that cannot write offers no edit.
- A refusal shows its reason beside the field, which keeps the typed text.
- The field and any button are drawn in the overlay, as the outline is: never in the picture, a
  Markdown copy or an HTML export.
- New page code goes in its own module (for example `src/page/modules/diagramTextEdit.ts`), wired from
  `diagramPick.ts` and `runtime.ts`.

### The messages

- A page message (for example `previewDiagramTextEdit`) carries `editId`, the lines of the block, the
  picked `DiagramTarget` and the new text, with a bounded length. Its answer (for example
  `previewDiagramTextEditResult`) carries `editId`, `ok` and, on a refusal, `reason`.
- Both are declared and validated in `src/core/protocol/` (`pageToHostMessages.ts`, `pageToHost.ts`,
  `hostToPage.ts`), routed in `src/session/pageMessages.ts`, and classed `reading-write` in
  `src/session/modeGate.ts`.

### The write

- The listers also give the span of the label alone, inside the element's `text`. One reading of the
  source keeps serving the page, the threads and this edit.
- A pure planner in `src/core/` (no DOM, no `vscode`) takes the document text, the target and the new
  text, and returns the text edit or a refusal. The host finds the element again with
  `isTargetElement`, at the exact positions sent, never by a guess.
- The planner writes the text so that Mermaid draws what was typed. It adds quotes or `#…;` entities
  where the type's grammar needs them, and keeps the shape, the arrow style, the id, classes and
  `@{…}` properties.
- **Structure check.** Before returning an edit, the planner lists the new source with `readDiagram`
  and compares it with the old one. The elements must be the same, in the same order, with the same
  kind, id, ends and drawn name, and only the text of the edited element may differ. Otherwise the
  edit is refused.
- The host applies the edit through `SourceEditController.apply`: one undo step, indent, quote marks
  and line endings kept, and no other byte changed.
- `src/session/features/sourceEdits.ts` has 694 lines against a limit of 800: put the handler in its
  own file if it would pass the limit.
- A diagram kept in a `.mmd` file is **Q4**. Threads on the edited element are **Q5**.

Refusals:

| State at the save | Message |
| --- | --- |
| The document changed, or the element is no longer at its positions | "The preview is out of date. Try again once it has refreshed." (the existing `STALE_REQUEST`) |
| A Markdown edit of a block is open | "Save or cancel the open Markdown edit before editing a diagram text." |
| The structure check fails | "This text cannot be written without changing the diagram. Nothing was changed." |
| The host could not apply the edit | "VS Code could not apply the diagram edit.", or the read-only reason |

### Requirements and documentation

- One new SwRS, created with `okfreq new`, holds this behaviour, its limits and its refusals. Its scope
  and parent StRS are chosen under `requirements/guidelines/project.guidelines.md`. A new or changed
  StRS goes to the owner for approval.
- `SwRS-MDOKFSTUDIO-REVIEW-091` (S2, S4) says what a pick now offers. Code and tests carry the
  `@implements_req` and `@tests_req` markers. Then `just requirements-update`, and a dated entry in
  `requirements/tiers/log.md`.
- `docs/user/mermaid.md` gets a section on editing a text in the drawing, with the clip's GIF.
  `docs/user/review-comments.md` ("Pick an element and comment it") links to it.
- No rendered syntax changes, so the writing skill is unchanged.

### The clip

A new clip in `docs/demo-video/clips/<clip>/` (for example `edit-mermaid-text`), made with
`just clip`. It is one continuous shot in one VS Code window: the pointer never goes to another
application, and the diagram stays in view. Three beats, in this order:

1. **A loaded diagram.** The document opens on a Mermaid diagram with a fair number of boxes and
   labelled arrows, all readable at the clip's size and in the 960 px GIF.
2. **A structural change, by comment.** The pointer clicks a box, presses **Comment** and asks to split
   it in two. The agent carries it out: the box becomes two boxes on screen. How the agent is filmed
   is **Q6**.
3. **A text change, directly.** The pointer clicks another element, its text is edited in place, and
   the diagram is redrawn with the new text.

The order of work is the guideline's: a storyboard draft with trial pictures, the maintainer's edits
and approval, then the take. The length stays within 5 to 30 s, and the storyboard says why if it
passes 12 s. The take uses the VSIX packaged from the branch, since the feature is not released. It
needs an unlocked screen with a work area of at least 1920x1080 physical pixels, and no app-window
test running at the same time.

## Out of scope

- Any structural change by direct edit: adding, removing, splitting or linking elements, or changing an
  id, a shape or an arrow style.
- Adding a label to an arrow that has none.
- PlantUML, Vega, draw.io, Excalidraw, and Mermaid types whose elements cannot be picked today.
- A keyboard way to pick an element (none exists today).
- A change to how the agent reads or answers comments.

## Evidence

- **C1**: Unit tests of the planner cover a box and an arrow label of each type, in every written form
  the listers read (quoted, unquoted, Markdown string, `@{ label: … }`, both flowchart arrow forms).
  The new source differs from the old one by that label only.
- **C2**: Texts that hold characters of the grammar (`"`, `]`, `|`, `;`, `#`, `:`, `end`, `-->`) are
  either written so that the locked Mermaid draws exactly the typed text, or refused. Checked by
  drawing the result in Chromium, as `test/page/diagramTypesInChromium.test.ts` does.
- **C3**: The structure check refuses an edit that would change an element, an id, an end or the order,
  and the document stays byte for byte the same.
- **C4**: Page tests in Chromium: the field opens over the picked element with its bare label, Enter
  saves, Escape writes nothing, and a refusal keeps the typed text and shows its reason.
- **C5**: No edit is offered on a group, on an arrow with no label, on another Mermaid type or diagram
  kind, or in a Studio that cannot write. **Comment** still works on every element it worked on: the
  existing tests of `SwRS-MDOKFSTUDIO-REVIEW-091` pass with their assertions' intent unchanged.
- **C6**: Session tests: each refusal of the table gives its message and leaves the document unchanged.
  A diagram in a list item or a quote, and a CRLF document, keep their indent, marks and line endings.
- **C7**: In real VS Code, a scenario beside `test/integration/realInput/diagramPick.ts` edits a box
  and an arrow label with the mouse and the keyboard, sees the redrawn diagram, and one undo restores
  the document.
- **C8**: `just requirements-lint` passes with the new SwRS and its tests, and `just check` passes on
  the rebased head. The pull request CI is green at the same commit, and the real VS Code jobs are run
  on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- **C9**: `just clip <clip> check` passes. The scenario's `verify` reads the file from disk: the box is
  split in two, the other element has its new text, and nothing else of the diagram changed.
- **C10**: The clip's key frames show the three beats in order: the whole diagram readable, the comment
  then the split box, the direct edit then the redrawn text. The maintainer approved the storyboard
  before the take, and watches the cut in the pull request.

## Questions for the Chief of Staff

- **Q1. Which gesture opens the text field, and when?** A first click must keep offering **Comment**.
  Proposed: an **Edit text** button beside **Comment**, plus a second click on the picked element. An
  element that already has a thread opens the thread on click, so it also needs a way in: proposed, an
  **Edit text** button in the thread's popover. Proposed too: reading mode only, as for the pick, and
  still available when comments are hidden or turned off, which means installing the pick without
  comments.
- **Q2. Can a box that shows its id be edited?** In `A --> B`, the text of A is its id, which arrows
  and styles use. Proposed: yes, by writing a label and keeping the id. A flowchart takes it inline
  (`A["New text"]`). In the other types it can need one more declaration line, such as
  `class A["New text"]`, and in a sequence diagram that line must not reorder the participants. The
  alternative is to offer no edit on such a box.
- **Q3. What do an empty text, a line break and a press outside do?** Proposed: an empty text is
  refused; a label's `<br/>` is shown and typed as written, in a one-line field; a press outside saves.
- **Q4. Does the edit also write a diagram kept in a `.mmd` file?** Its elements can be picked today,
  but no comment writes that file. Proposed: no edit there in 1.19.0. Writing it means editing a second
  file, with its own undo.
- **Q5. Should an edit update the thread on the edited element?** A thread is found again by the id or
  the two ends, so most survive a new text. Among several arrows between the same two ends, a reworded
  label loses its thread's target (`SwRS-MDOKFSTUDIO-REVIEW-088`, S3). Proposed: the same undo step
  also updates the stored target of the threads on that element.
- **Q6. Is the agent of the clip scripted?** In `comment-thread-in-file`, the scenario writes the file
  as an agent would, and the storyboard says so. Proposed: the same here, because a real agent's timing
  and answer change at each take. Should the box split and the thread go away in the same write?
