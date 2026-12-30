# Edit the text of a Mermaid box or arrow label from the preview

## Goal

A reader of the preview can already click a box or an arrow of a Mermaid diagram and comment on it.
With this change they can also correct its text there, without looking for it in the source:
double-click the element, edit its text in place, and the diagram is redrawn with the new text. The
edit changes text only. A structural change (split a box, add an arrow) stays a comment for an agent.

A short clip shows both ways on one diagram. The change ships in release 1.19.0, in batch-16.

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
| Q1: double-click only, with no **Edit text** button in the pick or in the thread popover. It opens the field also when the element has a thread, and when comments are hidden or off. Reading mode only | "In the preview" |
| Q2: a box that shows its id can be edited: a label is written and the id is kept | "The write" |
| Q3: an empty text is refused; `<br/>` is shown and typed as written, in a one-line field; Enter saves, Escape cancels, and a press outside cancels | "In the preview" |
| Q4: no edit of a `.mmd` file in 1.19.0; it is filed apart | "Out of scope" |
| Q5: the same undo step updates the stored target of the element's threads | "The write" |
| Q6: the clip's agent is scripted, and the storyboard says so | "The clip" |

## What exists today

- `src/page/modules/diagramPick.ts` handles the pointer on a drawn diagram, in reading mode only. A
  click picks the element, outlines it and shows **Comment**; a click on an element that has a thread
  opens the thread. It is installed in `src/page/runtime.ts` only when comments are enabled, and it
  offers nothing while they are hidden.
- A double-click has no behaviour of its own (`SwRS-MDOKFSTUDIO-WORK-019`, S10). `commentThreads.ts`
  and `imageRetarget.ts` listen to `dblclick` only to stop it in some places.
- `src/page/modules/diagramHit.ts` ties a point of the drawing to an element of the source;
  `spotRect` gives its place in the window.
- `src/core/comments/readDiagram.ts` lists the elements of a source, with one lister per type
  (`flowchartSource.ts`, `sequenceSource.ts`, `classSource.ts`, `stateSource.ts`, `erSource.ts`). The
  `text` of a `DiagramElement` includes syntax: `[Review]`, `-->|yes|`, `as Alice`, `: Waiting`. For a
  box with no written label, it is the id.
- `src/core/comments/diagramPassage.ts` finds a diagram's source in the document, with its indent and
  quote marks, and converts positions to offsets.
- A thread on an element is stored in the Markdown file, with a `<target kind="diagram">` that holds
  the element's text and positions. It is found again by the id or the two ends, then by the text.
- `src/session/features/sourceEdits.ts` applies the small edits the page asks for in reading mode
  (`previewCheckboxToggle`), each as one undo step.

## What changes

### What can be edited

- The types whose elements can be picked today: `flowchart`, `graph`, `flowchart-elk`,
  `sequenceDiagram`, `classDiagram`, `classDiagram-v2`, `stateDiagram`, `stateDiagram-v2` and
  `erDiagram`. The other limits of a pick stay (no element beyond 500 arrows, none in included content
  or on the old side of a comparison).
- A **box**: its drawn label. Its id is never changed. A box drawn with its id because no label is
  written can be edited too: the field opens on the id, and saving writes a label that keeps the id.
- An **arrow**: its label, in both flowchart forms (`-->|yes|` and `-- yes -->`), and the text after
  the colon in the other types. An arrow with no label has no text to edit.
- Groups (subgraph, namespace, composite state, sequence `box`) keep **Comment** only. Class members,
  entity attributes, notes and titles are not editable, and other diagram kinds are unchanged.
- Only a diagram written in the document. One kept in a `.mmd` file keeps today's behaviour.

### In the preview

- A single click works as it does now, on every element: it picks and shows **Comment**, or opens the
  element's thread.
- A **double-click** on an editable element opens the text field, in reading mode only. It is the only
  way in: there is no **Edit text** button, in the pick or in the thread popover. On an element that
  cannot be edited, a double-click does no more than its clicks do today.
- The first click of a double-click may already show **Comment** or open the thread. When the field
  opens, both are gone. The double-click must work even where the popover opened by the first click
  covers the element, and the existing `dblclick` listeners must not swallow it.
- The double-click also works when comments are hidden, and when they are turned off. The edit is
  therefore wired in `runtime.ts` whatever the comment settings are. In those two cases a single click
  still offers no comment.
- The editor is a text field placed over the element, following it on scroll and zoom as the outline
  does. It opens focused, holding the label without its syntax (no brackets, bars, colon, `as` or
  surrounding quotes).
- The field has one line. A `<br/>` of the label is shown and typed as written.
- Enter saves. Escape cancels, and so does a press outside the field: nothing is written. An unchanged
  text writes nothing.
- An empty text is refused.
- A refusal shows its reason beside the field, which stays open with the typed text.
- While the field is open or its save is in flight, no other element is picked and no comment box
  opens. A Studio that cannot write opens no field.
- The field is drawn in the overlay, as the outline is: never in the picture, a Markdown copy or an
  HTML export.
- New page code goes in its own module (for example `src/page/modules/diagramTextEdit.ts`).

### The messages

- A page message (for example `previewDiagramTextEdit`) carries `editId`, the lines of the block, the
  picked `DiagramTarget` and the new text, with a bounded length. Its answer (for example
  `previewDiagramTextEditResult`) carries `editId`, `ok` and, on a refusal, `reason`.
- Both are declared and validated in `src/core/protocol/` (`pageToHostMessages.ts`, `pageToHost.ts`,
  `hostToPage.ts`). The page message is routed in `src/session/pageMessages.ts` and classed
  `reading-write` in `src/session/modeGate.ts`. It does not depend on comments being enabled.

### The write

- The listers also give the span of the label alone, inside the element's `text`. One reading of the
  source keeps serving the page, the threads and this edit.
- A pure planner in `src/core/` (no DOM, no `vscode`) takes the document text, the target and the new
  text, and returns the text edits or a refusal. The host finds the element again with
  `isTargetElement`, at the exact positions sent, never by a guess.
- The planner writes the text so that Mermaid draws what was typed. It adds quotes or `#…;` entities
  where the type's grammar needs them, and keeps the shape, the arrow style, the id, classes and
  `@{…}` properties. A typed `<br/>` stays a line break.
- **A box that shows its id** gets a label in the form of its type, and keeps its id: `A["New text"]`
  in a flowchart, `participant A as New text`, `class A["New text"]`, `state "New text" as A`, or an
  alias in an entity diagram. Where the type needs a declaration line, the planner adds it where the
  order of the elements stays the same (the participants of a sequence diagram, for example). If no
  place keeps the order, the structure check refuses the edit.
- **Structure check.** Before returning the edits, the planner lists the new source with `readDiagram`
  and compares it with the old one. The elements must be the same, in the same order, with the same
  kind, id, ends and drawn name, and only the text of the edited element may differ. Otherwise the
  edit is refused.
- **Threads.** The same write updates the stored target (text and positions) of every thread on the
  edited element. A thread on one of several arrows between the same two ends then keeps its arrow
  when the label is reworded (`SwRS-MDOKFSTUDIO-REVIEW-088`, S3, loses it today). This also holds when
  comments are hidden or off. One undo restores the text and the targets together.
- The host applies the edits through `SourceEditController.apply`: one undo step, with the indent,
  quote marks and line endings kept. No byte changes other than the label (or the label written for an
  id) and those targets.
- `src/session/features/sourceEdits.ts` has 694 lines against a limit of 800: put the handler in its
  own file if it would pass the limit.

Refusals:

| State at the save | Message |
| --- | --- |
| The text is empty or only spaces | "The text cannot be empty." |
| The document changed, or the element is no longer at its positions | "The preview is out of date. Try again once it has refreshed." (the existing `STALE_REQUEST`) |
| A Markdown edit of a block is open | "Save or cancel the open Markdown edit before editing a diagram text." |
| The structure check fails | "This text cannot be written without changing the diagram. Nothing was changed." |
| The host could not apply the edit | "VS Code could not apply the diagram edit.", or the read-only reason |

### Requirements and documentation

- One new SwRS, created with `okfreq new`, holds this behaviour, its limits and its refusals. Its scope
  and parent StRS are chosen under `requirements/guidelines/project.guidelines.md`. A new or changed
  StRS goes to the owner for approval.
- Existing SwRS to amend: `SwRS-MDOKFSTUDIO-WORK-019` (S10 and its criteria say that a double-click
  does nothing of its own and that the page has no double-click behaviour),
  `SwRS-MDOKFSTUDIO-REVIEW-091` (the double-click beside the pick) and `SwRS-MDOKFSTUDIO-REVIEW-088`
  (the thread of a label reworded by this edit).
- Code and tests carry the `@implements_req` and `@tests_req` markers. Then `just requirements-update`,
  and a dated entry in `requirements/tiers/log.md`.
- `docs/user/mermaid.md` gets a section on editing a text in the drawing, with the clip's GIF. It is
  where a reader learns of the double-click, since no button shows it. `docs/user/review-comments.md`
  ("Pick an element and comment it") links to it.
- No rendered syntax changes, so the writing skill is unchanged.

### The clip

A new clip in `docs/demo-video/clips/<clip>/` (for example `edit-mermaid-text`), made with
`just clip`. It is one continuous shot in one VS Code window: the pointer never goes to another
application, and the diagram stays in view. Three beats, in this order:

1. **A loaded diagram.** The document opens on a Mermaid diagram with a fair number of boxes and
   labelled arrows, all readable at the clip's size and in the 960 px GIF.
2. **A structural change, by comment.** The pointer clicks a box, presses **Comment** and asks to split
   it in two. The agent carries it out: the box becomes two boxes on screen. The agent is scripted: the
   scenario writes the file on disk as an external agent would, as in `comment-thread-in-file`, and
   the storyboard (`clip.md`) says so.
3. **A text change, directly.** The pointer double-clicks another element, its text is edited in place,
   Enter saves, and the diagram is redrawn with the new text.

The order of work is the guideline's: a storyboard draft with trial pictures, the maintainer's edits
and approval, then the take. The length stays within 5 to 30 s, and the storyboard says why if it
passes 12 s. The take uses the VSIX packaged from the branch, since the feature is not released. It
needs an unlocked screen with a work area of at least 1920x1080 physical pixels, and no app-window
test running at the same time.

## Out of scope

- Any structural change by direct edit: adding, removing, splitting or linking elements, or changing an
  id, a shape or an arrow style.
- Adding a label to an arrow that has none.
- The text of a diagram kept in a `.mmd` file: not in 1.19.0, filed apart as
  `edit-the-text-of-a-diagram-kept-in-a-mmd`.
- The direct edit in edit mode, and an **Edit text** button.
- PlantUML, Vega, draw.io, Excalidraw, and Mermaid types whose elements cannot be picked today.
- A keyboard way to pick or edit an element (none exists today).
- A change to how the agent reads or answers comments.

## Evidence

- **C1**: Unit tests of the planner cover a box and an arrow label of each type, in every written form
  the listers read (quoted, unquoted, Markdown string, `@{ label: … }`, both flowchart arrow forms).
  The new source differs from the old one by that label only.
- **C2**: Texts that hold characters of the grammar (`"`, `]`, `|`, `;`, `#`, `:`, `end`, `-->`) are
  either written so that the locked Mermaid draws exactly the typed text, or refused. A `<br/>` is
  drawn as a line break. Checked by drawing the result in Chromium, as
  `test/page/diagramTypesInChromium.test.ts` does.
- **C3**: The structure check refuses an edit that would change an element, an id, an end or the order,
  and the document stays byte for byte the same.
- **C4**: Page tests in Chromium: a double-click opens the field over the element with its bare label,
  a `<br/>` shown as written. Enter saves; Escape and a press outside write nothing; an empty text and
  any other refusal keep the field open with the typed text and the reason.
- **C5**: A double-click opens no field on a group, on an arrow with no label, on another Mermaid type
  or diagram kind, on a `.mmd` diagram, in edit mode, or in a Studio that cannot write. **Comment**
  still works on every element it worked on: the existing tests of `SwRS-MDOKFSTUDIO-REVIEW-091` pass
  with their assertions' intent unchanged.
- **C6**: Session tests: each refusal of the table gives its message and leaves the document unchanged.
  A diagram in a list item or a quote, and a CRLF document, keep their indent, marks and line endings.
- **C7**: In real VS Code, a scenario beside `test/integration/realInput/diagramPick.ts` edits a box
  and an arrow label with a real double-click and the keyboard, sees the redrawn diagram, and one undo
  restores the document.
- **C8**: `just requirements-lint` passes with the new SwRS and its tests, and `just check` passes on
  the rebased head. The pull request CI is green at the same commit, and the real VS Code jobs are run
  on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- **C9**: `just clip <clip> check` passes. The scenario's `verify` reads the file from disk: the box is
  split in two, the other element has its new text, and nothing else of the diagram changed. `clip.md`
  says that the agent is scripted.
- **C10**: The clip's key frames show the three beats in order: the whole diagram readable, the comment
  then the split box, the direct edit then the redrawn text. The maintainer approved the storyboard
  before the take, and watches the cut in the pull request.
- **C11**: Page tests in Chromium with the comment settings, one line per case:
  - comments shown, element with no thread: the field opens and **Comment** is gone;
  - comments shown, element with a thread: the field opens and the popover is closed, also when the
    popover would cover the element;
  - comments hidden: the field opens, and a single click offers no comment;
  - comments turned off: the field opens, and a single click offers no comment.
- **C12**: No **Edit text** button exists in the pick or in the thread popover.
- **C13**: For each type, a box that shows its id gets a label: its id, its arrows and the order of the
  elements are unchanged, and the drawing shows the new text. A sequence participant named only by its
  messages is one of the cases.
- **C14**: Session tests: after an edit, every thread on the element is found on it, including on one
  of several arrows between the same two ends, and with comments off. One undo restores the text and
  the stored targets together.

## Questions for the Chief of Staff

None: Q1 to Q6 were answered on 2026-12-30.
