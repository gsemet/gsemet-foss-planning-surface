# Comment an element of an Excalidraw drawing

Short name: `drawing-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order, each change stacked on the one before:

1. CR-731 (`diagram-elements`), "the Mermaid types change".
2. CR-732 (`mmd-elements`), "the `.mmd` change": the elements of a diagram kept in a file. It comes after CR-728, which
   moves the listing and planning of comments to the render worker.
3. CR-733 (`plantuml-elements`), "the PlantUML change".
4. CR-734 (`puml-elements`), "the `.puml` change". **Its branch is the base of this change.**
5. This change: Excalidraw, in the document and in a `.excalidraw` file.
6. `comment-an-element-of-a-draw-io-diagram` (`drawio-elements`), stacked on this one.

Code read at `origin/main` `adea5c41`, before all of them. What they deliver is taken from their specifications, not
from their code: **read that code first**, and use its names and places where this text differs.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. A1 to A9 are the answers `drawing-elements-A1` to `-A9`.

## Goal

On the base, a reviewer can comment one box, arrow or group of a Mermaid or PlantUML diagram. On an Excalidraw
drawing, only the whole drawing can be commented.

After this change, the reviewer points at a shape, a text, an arrow or a frame of an Excalidraw drawing, clicks it,
presses **Comment** and saves, exactly as on the other diagrams. It works for a drawing written in the document and for
one kept in a `.excalidraw` file. The thread is stored in the Markdown document. The scene and the file are never
changed.

## Decisions

1. A1, forms: every drawn form offers elements: the `excalidraw` fence, `{excalidraw}` with a body, `{excalidraw}`,
   `{figure}` and `{image}` with the path of a `.excalidraw` file, and an image link to one alone on its line. The
   exported `.excalidraw.svg` and `.excalidraw.png` pictures offer none. The file is never written.
2. A2, elements: see the table of "What an element is". A drawing with more than 500 arrows offers no element.
3. A3, stored target: no new attribute. `id` is the id of the element, always stored, arrows included. `from` and `to`
   are the ids of the connected elements; an end that is connected to nothing takes the outside sign of the PlantUML
   change. The text is the label as the source writes it, else the id. `start` and `end` are the place of that text in
   the fence or in the file. Finding it again follows the shipped rule (REVIEW-088).
4. A6, proof first: the coder proves in Chromium that the drawn picture gives the area of each element **before coding
   the rest**, and reports.
5. A7: CFM 0.2, not published yet, is extended. There is no new version.
6. A8: two stacked changes by format, each with the document and the file forms: Excalidraw first (this one), then
   draw.io. If the draw.io proof fails, draw.io may slip past 1.19.0 and Excalidraw ships.
7. A9: the texts of `StRS-MDOKFSTUDIO-REVIEW-002` are in "Requirements". They are a draft until the owner approves them.
8. A1 (page), A4 and A5, and the draw.io lines of A2 and A3, are about draw.io only. That change applies them.

The decisions of CR-731 to CR-734 carry over. Those that matter here:

- **Clicks on a file** (`diagram-elements-Q10`, `mmd-elements-Q2`): the click table of "Page" below.
- **Rank** (`diagram-elements-Q13`): a diagram file counts, also when it cannot be read.
- **An element is tied to exactly one, or it is not picked.** A source that cannot be read in full gives no element.
- Picking is in reading mode only, one thread per element, with no keyboard picking and no new message.

## What an element is

The stored words stay `box`, `arrow` and `subgraph` (A2). "Type" is the `type` of the element in the scene.

| Stored word | Types | What else picks it |
| --- | --- | --- |
| `box` | `rectangle`, `diamond`, `ellipse`, `image`, and a `text` that is bound to nothing | the text bound to it |
| `arrow` | `arrow`, connected or not, straight, curved or elbowed | the text bound to it (its label) |
| `subgraph` | `frame`, `magicframe` | nothing (question 4) |

**Never an element:** a group made with `groupIds` (the click picks the member under it), `line`, `freedraw`,
`embeddable` and `iframe`, an element with `isDeleted: true`, an element that the engine does not draw, and any other
type. A bound text is never an element of its own: when its container is not one, it picks nothing.

**Id.** The value of the `id` of the element. An element without an `id`, or whose `id` is written on two elements of
the scene, is not picked: the engine gives a random id to these.

**Ends of an arrow.** `from` is `startBinding.elementId` and `to` is `endBinding.elementId`, whatever the arrow heads.
An end connected to something that is not an element (a `line`, a deleted element) keeps the id the scene writes, as the
PlantUML change does for its small marks. An end without a binding takes the outside sign (question 1).

**Stored text.** One run of the source:

- the characters between the quotes of `text`, of the element or of the text bound to it. It is `text`, not
  `originalText`. JSON escapes stay as written: a label on two lines is one run that holds `\n` as two characters;
- without a label, or with an empty one, the characters between the quotes of the `id` of the element. This is also
  the case of a frame, as A3 is written (question 4).

In `docs/cfm/0.2/files/flow.excalidraw`, the text "Sketch" is on line 59 and the arrow `link` starts on line 70:

```text
<target kind="diagram" diagram="1" element="box" id="idea-label" start="59:16" end="59:21">
Sketch
</target>
```

```text
<target kind="diagram" diagram="1" element="arrow" id="link" from="idea" to="share" start="70:14" end="70:17">
link
</target>
```

**Finding it again** is the shipped rule: the id; for an arrow whose id is gone, its two ends; then the exact text; then
the nearest place. As the id is always stored, a reworded label, a moved shape or an arrow connected elsewhere keeps its
thread. The rule "an arrow is looked for by its text only when it carries a label" is decided here without the
flowchart syntax (`linkHasLabel` in `diagramTarget.ts`): the stored text is a label when it is not the id.

## What the engine draws

Read on 2026-12-28 in the code of `@excalidraw/excalidraw` 0.18.1, the version locked on `main`. Nothing was run. The
proof below checks these facts.

- `exportToSvg` writes no element id on the shapes: `data-id` is written in the engine's own test mode only. A frame
  has its id on its `clipPath`, and an arrow with a label has a mask named `mask-<id>`.
- The elements are drawn in the order of the scene, each followed by the text bound to it. Embeddables come last.
- `restore` drops an element whose width and height are both 0, and one of a type it does not know. It marks an empty
  text as deleted. It gives a random id to an element without one, and to the second one with the same id. The drawer
  calls it, and `exportToSvg` calls it again.
- The text bound to a shape is the first `text` that the shape names in `boundElements`. A text whose `containerId`
  names an element of the scene is not drawn alone, and is not drawn at all when that element does not name it back.
- What stands in a frame is cut at the edge of the frame. The name of a frame is drawn above it.
- An element with `angle` is turned around its centre. The dark look is a filter on the whole picture and moves nothing.
- A hand-drawn stroke is several paths that leave the exact outline of the shape by a few units.

The page has a limit too. `layOut` in `diagramElements.ts` lays the picture out without its `<style>` elements, so
without the fonts of the scene: the measured width of a text is then not the drawn one. The scene holds the width and
the height of each text.

## What changes, by area

### First, the proof (A6)

Before the rest is coded, a test in Chromium, with the real page bundle, draws one scene that holds: a rectangle, a
diamond, an ellipse, a free text and an image; the same turned; a shape cut by its frame; a hand-drawn filled shape; a
straight, a curved and an elbowed arrow, each with and without a label; and a frame. It shows that the page gets the
area of each, tied to its id, in the light and in the dark look. For an arrow, it gets the line too.

The coder reports the result and the way chosen to the Chief of Staff. When a type of element fails, the coder says
which one and waits for the answer.

The way is the coder's choice. The drawer (`src/page/modules/excalidrawPreview.ts`) is the only place that has the
restored scene and the SVG together, so it can write the names or the areas into the SVG it returns. Whatever the way:

- the picture looks the same as before, and stays a `data:` picture that loads nothing;
- no engine is added to the common page scripts, and no package is added or upgraded;
- an area comes from the drawing that is shown, never from another version of the scene.

### Reading the scene (`src/core/comments/`)

- A new pure module, for example `excalidrawSource.ts`, reads the text of a scene and returns the shape the other
  readers return. The entry point that the base gives a diagram kind chooses it for `excalidraw`.
- `JSON.parse` gives no position, so the module finds the place of each `id` and `text` itself. What it reads must
  always equal what `JSON.parse` reads: escapes, spaces, and a key written twice (the last one counts).
- What is a scene is decided by one rule, shared with the drawer: the one of `parseExcalidrawScene` in
  `src/page/modules/excalidrawScene.ts`. `src/core` cannot import the page, so the rule moves to `src/core` or is given
  to the reader. It is not written twice. A text that is not a scene gives no element.
- The limit of 500 arrows (`MAX_LINKS` in `flowchartSource.ts`) counts the arrows that are elements.
- Reading costs a time that grows with the length of the text, not faster, also on hostile texts. A scene can hold
  pictures in `files`, up to the 5 MiB of a file: they are skipped, not kept.
- The checks on the kind that the base has in `inFileSource.ts` and `diagramPassage.ts` accept `excalidraw`, for a
  drawing written in the document and for a file.

### Host and worker (`src/session/`)

- Listing the threads, checking that a new comment stands on its element, planning **Set target** and following an
  element when the document or the file changed (REVIEW-084) work on an Excalidraw drawing with the shipped outcomes.
- A `.excalidraw` file is read by the machinery of the `.mmd` change and in no other way: the rules of the render
  (allowed folders, size, include budget), in the Node worker, through the file queries of the web worker, or on the
  host without a worker.
- The markers go around the top-level block that holds the scene or names the file. The positions count in the text
  that the "Diagram source" panel shows, from line 1. A byte order mark and CRLF move no line and no column.
- When the file changes: a moved element is found at its new place. An element that is gone, or a file that is missing
  or refused, gives "Target not found", with no orphan and no error. While the comment box is open, a moved element is
  followed. A changed text, id or end writes nothing, keeps the typed text and shows the shipped alert with **Select
  again**.

### Page (`src/page/modules/`)

- `diagramElements.ts` ties each drawn element to one element of the source. What is about Excalidraw goes in its own
  module.
- `diagramHit.ts` accepts a drawn Excalidraw diagram (`data-diagram-kind="excalidraw"`), of the document and of a file.
- **Areas.** Of a turned shape, the upright rectangle around it. Of a shape cut by its frame, the part that shows. Of an
  arrow, its line and its label. A click between the dashes of a line or inside an empty shape counts.
- **Priority**, as shipped: a box, then an arrow, then a group; of two boxes, the smaller. A free text laid over a
  rectangle is then picked before the rectangle. An arrow is taken within 6 pixels of its line (question 3).
- **`diagramPick.ts`**: the click table of the `.mmd` change applies to a drawing of a file. In reading mode, with "no
  comment offered" for a preview that cannot write, a comment box already open or a save in flight:

  | Click | On an element without a thread | On an element with a thread | Beside every element |
  | --- | --- | --- | --- |
  | plain, comments offered | picks it; the file does not open | opens its thread; the file does not open | opens the file |
  | Ctrl or Cmd | opens the file | opens the file | opens the file |
  | plain, comments hidden or turned off | opens the file | opens the file (no highlight shows) | opens the file |
  | plain, no comment offered | opens the file | on its highlight, opens its thread; the file does not open | opens the file |

  In edit mode, a plain click opens the source editor of the block, a Ctrl or Cmd click on the drawing opens the file,
  and a saved highlight opens its thread. A click on a `line`, a `freedraw` or an embeddable is a click beside every
  element, unless an element is under it. When a drawing of the document is clicked, its lines are still shown in the
  text editor.
- The outline, **Comment**, **Set target**, the badge and every text are unchanged.
- Size limit of 800 lines per file: `commentCompose.ts` (792), `commentThreads.ts` (788) and
  `src/session/features/comments.ts` (762) get no new behaviour, and the size baseline does not grow.

### Still not offered

- The exported `.excalidraw.svg` and `.excalidraw.png`: they are pictures, and keep the comments of pictures.
- draw.io (the next change) and charts.
- A drawing with more than 500 arrows, one that cannot be drawn or is empty, a refused file.
- Included content, the old side of a comparison, edit mode, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved). Two authored texts change, word for word, and no other:
  - in "Rationale and constraints", the line that starts with "Selections in diagrams":

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or
    > a group of a Mermaid or PlantUML box-and-arrow diagram, or of an Excalidraw drawing, comments on that element, and
    > a selection inside one code block comments on that exact passage, the source left unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)`:

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or of an Excalidraw
    > drawing, and a Comment button appears beside it

  They are a draft until the owner approves them (question 6). `approved_by` and `approved_at` are then set again, the
  PR lists both texts under "Approved requirements changed", and the owner's review is requested on the PR.
- **REVIEW-087 to REVIEW-092**: each place where the base names the diagrams that have elements. REVIEW-088 also gets
  what is an element of a scene, its id, its ends and its text, unless a new SwRS made with `okfreq new` fits better.
- **REVIEW-084 and -085**: only where the base names the kinds of diagram.
- **DIAG-036** (clicks on a drawing): a click on an element of a file picks it, a click beside every element opens the
  file.
- **DIAG-030**: only when the drawer writes names or areas into the picture.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed), path S3, step 1: the case of an element of a diagram file also names an
  Excalidraw file. Its use case diagram stays in agreement.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`: the section "An element of a diagram" and its table row: what is an element of a scene, its
  id, ends and text, JSON escapes kept as written, the forms, and what is never an element. The sentences that keep
  targets to the kinds of the base name Excalidraw too, and so does the list of what 0.2 does not define. One new
  example, with its result in `test/core/render/cfm-spec-examples/0.2.json`. The version stays "0.2, draft";
  `docs/cfm/0.1/` does not change.
- `docs/user/review-comments.md`, the section on elements of a diagram: the same in the user's terms, `line`, freehand
  drawing, embedded pages and `groupIds` groups named as not offered.
- `docs/user/excalidraw.md`, section "Clicks": what a click on an element does, with a link to the section above.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the "Review threads" sentence of `SKILL.md`, and
  `references/examples.md` where it lists the diagrams that have elements. `skills/review/SKILL.md`: the paragraph on
  `<target kind="diagram">`; the file is at its limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- draw.io, charts, and any change to what Mermaid and PlantUML offer.
- Elements in the exported pictures, and in the scene an exported SVG can embed.
- `groupIds` groups, `line`, `freedraw` and embeddables as targets, and one point or one end of an arrow.
- Writing in a `.excalidraw` file, or showing threads when it is opened alone.
- Changing how a scene is drawn, the version of the engine, the fonts or a setting.
- Several elements in one thread, a second thread on one element, picking in edit mode or with the keyboard.
- A new CFM version; a feature clip.

## Evidence

A check that guards a shipped file reads that file at the head under test, not a copy. "Chromium" is the real page
bundle and the shipped drawer in the headless browser of `test/page/`. Each behaviour has a test that fails before the
change.

- **C1**: Chromium, the proof of A6, kept as a test: on the scene of "First, the proof", each element of the source is
  found in the drawing under its id, and the test fails when one is missing or when the scene lists none. Each area is
  within 1.5 CSS pixels of the drawn shape, the hand-drawn strokes counted; the one of a text, of the rectangle the
  scene gives. Light and dark.
- **C2**: `test/core/comments/`, reading: for each type of the table, the element, id, ends, text and positions. A bound
  text gives the text of its container. No label, an empty one, a label with `\n`, `\"`, `\u00e9` and an emoji. An arrow
  bound at both ends, at one, at none, and to a `line`. Nothing of "Never an element" is listed. An id that is missing
  or used twice gives no element, and the other elements stay.
- **C3**: `test/core/comments/`: the reader and `JSON.parse` agree on compact and indented scenes, a key written twice,
  `id` and `text` keys nested in `customData`, `files` and `appState`, and strings that look like JSON. Invalid JSON,
  another `type`, no `elements` list and 501 arrows give no element; 500 arrows do, with deleted ones on top.
- **C4**: cost: the characters read per character of source do not grow with the source, on hostile texts and on a
  scene with a 4 MiB picture (model: `flowchartSourceCost.test.ts`).
- **C5**: `test/core/comments/`, finding again: a reworded label, a moved element and an arrow connected elsewhere are
  found by their id. With the id gone: an arrow alone between its two connected ends is found, a box and an arrow with a
  label are found by their exact text, an arrow without a label whose end changed is not.
- **C6**: Chromium, for each type of the table, in a fence and in a file: it is outlined, picked, commented with the
  button and with the shortcut, and highlighted once saved. The text bound to a shape picks the shape, the label of an
  arrow picks the arrow, a member of a `groupIds` group picks the member, a free text over a rectangle picks the text. A
  shape in a frame is picked before the frame, and its part cut by the frame offers nothing.
- **C7**: Chromium: a `line`, a `freedraw`, an embeddable and the empty background offer nothing, in a scene that offers
  other elements. A scene whose elements do not agree (a bound text its container does not name, a container that is
  deleted, an element of size 0) picks the right element or nothing, never another one.
- **C8**: `test/session/`, for each form of A1: the create writes the markers and the thread block only, one undo
  removes them, and no byte of the scene or of the file changes. **Set target** changes the `<target>` element alone,
  also on a thread around the whole drawing.
- **C9**: `test/session/`, the file changes on disk: a moved element is found, a deleted one is posted "Target not
  found", and is found again when the first text comes back. A missing, a refused and an over-budget file give "Target
  not found", no orphan and no error.
- **C10**: `test/session/`, the document or the file changes while the box is open: a moved element is saved at its new
  place; a changed text, id or end writes nothing, keeps the typed text and shows the shipped alert.
- **C11**: positions: a file with a byte order mark, one with CRLF and one with blank lines at the top, a fence inside a
  list item, a directive with options. The stored text holds no carriage return.
- **C12**: rank, with the same result on the page and in the host: Mermaid, PlantUML and Excalidraw diagrams, written
  and in files, a refused `.excalidraw` file and the same file shown twice, mixed between two markers.
- **C13**: Chromium, every cell of the click table and the edit mode lines under it, on a drawing of a file: each click
  does the one thing stated. The row "no comment offered" is taken in its three states. A click on a `line` with no
  element under it opens the file.
- **C14**: `test/page/excalidrawClick.test.ts` (DIAG-036) keeps its cases. Its click in the reading mode is on the
  centre of the picture, at the edge of the rectangle of the sample scene: it moves beside every element, and the PR
  says why.
- **C15**: Chromium: each case of "Still not offered" shows no outline and no button, the two exported forms and a
  draw.io drawing included. The Markdown copy and the HTML export hold no overlay.
- **C16**: C8 to C10 give the same results in the Node worker, in the web worker with its file queries answered by the
  host, and on the host without a worker.
- **C17**: real VS Code (`test/integration/realInput/`, called from its `run.ts`): with the mouse, a box of a scene
  written in the document and an arrow of a `.excalidraw` file are commented. The file does not open and keeps its bytes;
  the document holds both targets; one undo removes each.
  `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C18**: the path S3 of `StRS-MDOKFSTUDIO-DIAG-007` is walked with a `.excalidraw` file too, in
  `test/walks/diagrams.test.ts` and `test/integration/acceptance/diagrams.acceptance.ts`: a click on an element shows
  **Comment** and the file stays closed, a click beside every element opens it.
- **C19**: visual, light and dark: a highlighted and a picked box, arrow and frame. The pictures are in the PR. The
  existing Excalidraw pictures (`test/visual/excalidrawScenarios.ts`) do not change.
- **C20**: the tests of CR-731 to CR-734 and of what they stand on pass. Only an assertion that an Excalidraw drawing
  offers nothing may change, and the PR says why for each.
- **C21**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass, and `docs/cfm/0.1/` has no change.
- **C22**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are word for word the approved
  ones and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C23**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

1. **Which sign for an end connected to nothing?** A3 says "the outside sign of CR-733", which has three: `[`, `]` and
   `?`. A PlantUML source writes one of them; a scene writes none. Proposal: `?` for both ends, as `[` and `]` say left
   and right. It is a stored format.
2. **An arrow with a free end whose id is gone.** The shipped rule then looks for the arrow with the same two ends. With
   `?` at both ends, it takes any other free arrow of the drawing when there is only one, and the comment moves to an
   arrow it was not about. Proposal: a sign is not an identity, so such an arrow is looked for by its label only, else
   "Target not found". This departs from "the shipped rule" of A3.
3. **An arrow inside a large rectangle.** Drawings often use a big rectangle as a zone, with shapes and arrows in it.
   With the shipped order, a box before an arrow, no arrow inside that rectangle can ever be picked. Proposal: an arrow
   in reach wins over a box that contains its whole line. It changes what the owner gets.
4. **The name of a frame.** A3 names `text` only, so the text stored for a frame is its id. The scene has the name of
   the frame in `name`, and the drawing shows it above the frame. Proposal: `name` is the stored text when it is
   written, and a click on the drawn name picks the frame, as the title of a Mermaid subgraph does.
5. **What the comment box quotes.** The base quotes the source: the id, then the text. The ids of Excalidraw are random
   (`hQ3xV…`), so the box would show `hQ3xV…Review`. Proposal: quote the label alone, with its line breaks shown as
   spaces; for an arrow, the labels of its two ends and its own; the id only where there is no label.
6. **The wording of `StRS-MDOKFSTUDIO-REVIEW-002`** (A9) is a draft until the owner approves it. The two texts above are
   the ones to show them.
