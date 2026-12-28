# Comment an element of an Excalidraw drawing

Short name: `drawing-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order, each change stacked on the one before:

1. CR-731 (`diagram-elements`), "the Mermaid types change".
2. CR-732 (`mmd-elements`), "the `.mmd` change": the elements of a diagram kept in a file. It comes after CR-728, which
   moves the listing and planning of comments to the render worker.
3. CR-733 (`plantuml-elements`), "the PlantUML change".
4. CR-734 (`puml-elements`), "the `.puml` change". **Its branch is the base of this change.**
5. This change: Excalidraw, in the document and in a `.excalidraw` file.
6. `comment-an-element-of-a-draw-io-diagram` (`drawio-elements`), "the draw.io change", stacked on this one.

Code read at `origin/main` `adea5c41`, before all of them. What they deliver is taken from their specifications, not
from their code: **read that code first**, and use its names and places where this text differs.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. A1 to A9, D1 to D7, E1, E2 and G1 to G3 are the answers `drawing-elements-A1` to `-G3`.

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
   are the ids of the connected elements. The text is the label as the source writes it, else the id. `start` and `end`
   are the place of that text in the fence or in the file. Finding it again follows the shipped rule (REVIEW-088), with
   the two departures D2 and G2.
4. D1: an arrow end connected to nothing is stored as `?`, at both ends.
5. D2: an arrow with a `?` end whose id is gone is looked for by its label only, else "Target not found".
6. G2: the element with the stored id stays the element of the thread, whatever its stored word is now.
7. D3: an arrow in reach wins over a box that contains its whole line. Mermaid and PlantUML keep their order.
8. D4: the `name` of a frame, when it is written, is its stored text, else the id. A click on the drawn name picks the
   frame.
9. G3: a click on the label of a box, drawn outside its shape, picks the box.
10. D5: the comment box quotes the label alone, its line breaks as spaces. An arrow quotes its two end labels and its
    own. The id shows only where there is no label. The stored text stays as A3 says.
11. E2: an element whose label, id or end id is over 10 000 UTF-16 code units offers nothing. A blank label gives the id.
12. A6, proof first: the coder proves in Chromium that the drawn picture gives the area of each element **before coding
    the rest**, and reports.
13. A7: CFM 0.2, not published yet, is extended. There is no new version.
14. A8: two stacked changes by format, each with the document and the file forms: Excalidraw first (this one), then
    draw.io. If the draw.io proof fails, draw.io may slip past 1.19.0 and Excalidraw ships.
15. E1: the approved texts say "frame" for Excalidraw, never "group". The final texts, which replace those of A9, are in
    "Requirements". They are a draft until the owner approves them.
16. About draw.io only: the page part of A1, A4, A5, the draw.io lines of A2, A3 and D5, D6, D7 and G1. The draw.io
    change applies them. It also uses the rules D1 to D3, D5, E2, G2 and G3 of this change: write them so that a second
    kind of drawing can take them, not a second time.

The decisions of CR-731 to CR-734 carry over. Those that matter here:

- **Clicks on a file** (`diagram-elements-Q10`, `mmd-elements-Q2`): the click table of "Page" below.
- **Rank** (`diagram-elements-Q13`): a diagram file counts, also when it cannot be read.
- **An element is tied to exactly one, or it is not picked.** A source that cannot be read in full gives no element.
- Picking is in reading mode only, one thread per element, with no keyboard picking and no new message.

## What an element is

The stored words stay `box`, `arrow` and `subgraph` (A2). "Type" is the `type` of the element in the scene.

| Stored word | Types | What else picks it |
| --- | --- | --- |
| `box` | `rectangle`, `diamond`, `ellipse`, `image`, and a `text` that is bound to nothing | the text bound to it, also where it is drawn outside the shape (G3) |
| `arrow` | `arrow`, connected or not, straight, curved or elbowed | the text bound to it (its label) |
| `subgraph` | `frame`, `magicframe` | the name drawn above it (D4) |

**Never an element:** a group made with `groupIds` (the click picks the member under it), `line`, `freedraw`,
`embeddable` and `iframe`, an element with `isDeleted: true`, an element that the engine does not draw, and any other
type. A bound text is never an element of its own: when its container is not one, it picks nothing.

**Id.** The value of the `id` of the element. An element without an `id`, or whose `id` is written on two elements of
the scene, is not picked: the engine gives a random id to these.

**Ends of an arrow.** `from` is `startBinding.elementId` and `to` is `endBinding.elementId`, whatever the arrow heads.
An end connected to something that is not an element (a `line`, a deleted element) keeps the id the scene writes, as the
PlantUML change does for its small marks. An end without a binding, or whose `elementId` is absent or empty, is `?`
(D1).

**Label.** The value of `text`, of the element or of the text bound to it; of a frame, the value of its `name`. It is
`text`, not `originalText`. A label that is absent, empty or only white space is no label (E2): the name that the engine
then draws above a frame ("Frame" or "AI Frame") is not in the source, so it is no label either.

**Stored text.** One run of the source: the characters between the quotes of the label or, without a label, those
between the quotes of the `id` of the element. JSON escapes stay as written: a label on two lines is one run that holds
`\n` as two characters.

**Too long** (E2). An element whose stored text, id, `from` or `to` is over 10 000 UTF-16 code units (`MAX_BODY_LENGTH`
in `commentModel.ts`, the limit of the stored format) offers nothing. The other elements of the drawing stay. A label
that is too long does not fall back to the id.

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

An arrow `a1` of another scene, from `idea` to nothing and without a label, has `from="idea" to="?"` and the text `a1`.

**Finding it again.** As the id is always stored, a reworded label, a moved shape or an arrow connected elsewhere keeps
its thread. The search goes in this order:

1. The element with the stored id, whatever its stored word is now (G2). The shipped rule looks among the elements of
   the stored word only. The highlight is then the one of what the element is now, and the stored target is unchanged.
2. The id is gone: for an arrow whose two stored ends are both ids, the arrows between these ends, as shipped. For an
   arrow with a `?` end, this step is skipped (D2): `?` is not an identity, and any other free arrow would match.
3. Then the exact text, among the elements of the stored word, and the nearest place, as shipped. An arrow is looked for
   by its text only when it carries a label. This is decided without the flowchart syntax (`linkHasLabel` in
   `diagramTarget.ts`): the stored text is a label when it is not the id.
4. Else "Target not found".

These two departures are for the elements of a drawing: Mermaid and PlantUML targets are found as on the base, also a
PlantUML message whose end is `?`.

## What the comment box quotes

`elementQuote` in `diagramHit.ts` quotes the source, the id first. The ids of Excalidraw are random (`hQ3xV…`), so an
Excalidraw element is quoted by its label (D5):

| Element | Quote |
| --- | --- |
| a box or a frame with a label | the label, as the reader sees it: JSON escapes undone, line breaks shown as spaces |
| a box or a frame without a label | its id |
| an arrow | the label of its `from` end, its own label, the label of its `to` end, separated by spaces; each one that has no label is given by its id |

An end that is connected to nothing has no label and no id: its stored `?` stands there. An end connected to something
that is not an element is given by the id the scene writes. The arrow `link` of `flow.excalidraw` reads
`idea link share`: the texts of that scene lie over the shapes and are not bound to them. With "Draft" bound to one end,
"Done" to the other and "yes" to the arrow, it reads `Draft yes Done`.

The quote is what the box shows. The stored text is not changed by it. **Set target** quotes in the same way.

## What the engine draws

Read on 2026-12-28 in the code of `@excalidraw/excalidraw` 0.18.1, the version locked on `main`. Nothing was run. The
proof below checks these facts.

- `exportToSvg` writes no element id on the shapes: `data-id` is written in the engine's own test mode only. A frame
  has its id on its `clipPath`, and an arrow with a label has a mask named `mask-<id>`.
- The elements are drawn in the order of the scene, each followed by the text bound to it. Embeddables come last.
- `restore` drops a shape whose width and height are both 0, and an arrow, line or freedraw with fewer than two points.
  It also drops an element of a type it does not know. It marks an empty text as deleted. It gives a random id to an
  element without one, and to the second one with the same id. The drawer calls it, and `exportToSvg` calls it again.
- The text bound to a shape is the first `text` that the shape names in `boundElements`. A text whose `containerId`
  names an element of the scene is not drawn alone, and is not drawn at all when that element does not name it back.
- What stands in a frame is cut at the edge of the frame.
- The name of a frame is drawn above it, as a text of its own with a random id, put just before the frame. A name wider
  than the frame is cut and ends with `...`. A frame whose `name` is absent or `null` shows "Frame", a `magicframe` "AI
  Frame".
- An element with `angle` is turned around its centre. The dark look is a filter on the whole picture and moves nothing.
- A hand-drawn stroke is several paths that leave the exact outline of the shape by a few units.

The page has a limit too. `layOut` in `diagramElements.ts` lays the picture out without its `<style>` elements, so
without the fonts of the scene: the measured width of a text is then not the drawn one. The scene holds the width and
the height of each text, but not those of the name of a frame: the engine makes that text.

## What changes, by area

### First, the proof (A6)

Before the rest is coded, a test in Chromium, with the real page bundle, draws one scene that holds:

- a rectangle, a diamond, an ellipse, a free text and an image; the same turned;
- a shape cut by its frame, and a hand-drawn filled shape;
- a shape whose bound text is drawn outside it;
- a straight, a curved and an elbowed arrow, each with and without a label;
- a frame with a name, one with a name wider than itself, and one without a name.

It shows that the page gets the area of each, tied to its id, in the light and in the dark look. For an arrow, it gets
the line too. For a bound text and for the name of a frame, it gets the area of the text.

The coder reports the result and the way chosen to the Chief of Staff. When a type of element fails, the coder says
which one and waits for the answer.

The way is the coder's choice. The drawer (`src/page/modules/excalidrawPreview.ts`) is the only place that has the
restored scene and the SVG together, so it can write the names or the areas into the SVG it returns. Whatever the way:

- the picture looks the same as before, and stays a `data:` picture that loads nothing;
- no engine is added to the common page scripts, and no package is added or upgraded;
- an area comes from the drawing that is shown, never from another version of the scene.

### Reading the scene (`src/core/comments/`)

- A new pure module, for example `excalidrawSource.ts`, reads the text of a scene and returns the shape the other
  readers return, with the label that the quote needs. The entry point that the base gives a diagram kind chooses it for
  `excalidraw`.
- `JSON.parse` gives no position, so the module finds the place of each `id`, `text` and `name` itself. What it reads
  must always equal what `JSON.parse` reads: escapes, spaces, and a key written twice (the last one counts).
- What is a scene is decided by one rule, shared with the drawer: the one of `parseExcalidrawScene` in
  `src/page/modules/excalidrawScene.ts`. `src/core` cannot import the page, so the rule moves to `src/core` or is given
  to the reader. It is not written twice. A text that is not a scene gives no element.
- The limit of 500 arrows (`MAX_LINKS` in `flowchartSource.ts`) counts the arrows that are elements.
- Reading costs a time that grows with the length of the text, not faster, also on hostile texts. A scene can hold
  pictures in `files`, up to the 5 MiB of a file: they are skipped, not kept.
- The checks on the kind that the base has in `inFileSource.ts` and `diagramPassage.ts` accept `excalidraw`, for a
  drawing written in the document and for a file.
- The search (`findDiagramTarget` in `diagramTarget.ts`) follows "Finding it again" for a drawing, and stays as it is for
  the other kinds.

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
- `diagramHit.ts` accepts a drawn Excalidraw diagram (`data-diagram-kind="excalidraw"`), of the document and of a file,
  and quotes an element as "What the comment box quotes" says.
- **Areas.** Of a turned shape, the upright rectangle around it. Of a shape cut by its frame, the part that shows. Of an
  arrow, its line and its label. A click between the dashes of a line or inside an empty shape counts.
- **Label outside the shape** (G3) and **name of a frame** (D4): the area of the drawn text is also clicked for its
  element. The outline and the highlight stay on the shape and on the frame.
- **Priority**: a box, then an arrow, then a group, as shipped; of two boxes, the smaller shape. A free text laid over a
  rectangle is then picked before the rectangle. An arrow is in reach within 6 pixels of its line, or on its label.
- **An arrow inside a zone** (D3), for a drawing only: when the box to pick contains the whole line of the arrow in
  reach, the arrow is picked. The line is the drawn one, from end to end; its label does not count. A box that contains
  only a part of the line, such as the shape at the end of the arrow, is still picked before it.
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
- The outline, **Comment**, **Set target**, the badge and every text of the interface are unchanged.
- Size limit of 800 lines per file: `commentCompose.ts`, `commentThreads.ts` and `src/session/features/comments.ts` are
  close to it. They get no new behaviour, and the size baseline does not grow.

### Still not offered

- The exported `.excalidraw.svg` and `.excalidraw.png`: they are pictures, and keep the comments of pictures.
- draw.io (the next change) and charts.
- A drawing with more than 500 arrows, one that cannot be drawn or is empty, a refused file.
- An element whose label, id or end id is over 10 000 UTF-16 code units.
- Included content, the old side of a comparison, edit mode, a preview that cannot write.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved). Two authored texts change, word for word, and no other:
  - in "Rationale and constraints", the line that starts with "Selections in diagrams":

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or
    > a group of a Mermaid or PlantUML box-and-arrow diagram, or a shape, an arrow or a frame of an Excalidraw drawing,
    > comments on that element, and a selection inside one code block comments on that exact passage, the source left
    > unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)`:

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or a shape, an arrow
    > or a frame of an Excalidraw drawing, and a Comment button appears beside it

  They are a draft until the owner approves them. `approved_by` and `approved_at` are then set again, the PR lists both
  texts under "Approved requirements changed", and the owner's review is requested on the PR.
- **REVIEW-087 to REVIEW-092**: each place where the base names the diagrams that have elements. Also:
  - **REVIEW-088**: what is an element of a scene, its id, its ends and its text, unless a new SwRS made with `okfreq new`
    fits better. It states the two departures of a drawing: G2 (the stored id wins, whatever the stored word) and D2 (an
    arrow with a `?` end is not looked for by its ends), each with its test (C5).
  - **REVIEW-091**: S1, the order D3 for a drawing, and the clicks of D4 and G3; S3, the quote of D5; S4, the limit E2.
- **REVIEW-084 and -085**: only where the base names the kinds of diagram.
- **DIAG-036** (clicks on a drawing): a click on an element of a file picks it, a click beside every element opens the
  file.
- **DIAG-030**: only when the drawer writes names or areas into the picture.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed), path S3, step 1: the case of an element of a diagram file also names an
  Excalidraw file. Its use case diagram stays in agreement.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`: the section "An element of a diagram" and its table row: what is an element of a scene, its
  id, ends and text, the `?` end, the name of a frame, JSON escapes kept as written, the forms, the limit E2, and what is
  never an element. The steps of finding an element state D2 and G2. The sentences that keep targets to the kinds of the
  base name Excalidraw too, and so does the list of what 0.2 does not define. One new example, with its result in
  `test/core/render/cfm-spec-examples/0.2.json`. The version stays "0.2, draft"; `docs/cfm/0.1/` does not change.
- `docs/user/review-comments.md`, the section on elements of a diagram: the same in the user's terms, `line`, freehand
  drawing, embedded pages and `groupIds` groups named as not offered. It says that an arrow inside a large shape is
  picked before that shape, that the name of a frame picks the frame, and what the comment box quotes.
- `docs/user/excalidraw.md`, section "Clicks": what a click on an element does, with a link to the section above.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the "Review threads" sentence of `SKILL.md`, and
  `references/examples.md` where it lists the diagrams that have elements. `skills/review/SKILL.md`: the paragraph on
  `<target kind="diagram">`; the file is at its limit of 160 lines, so it is reworded, not extended.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- draw.io, charts, and any change to what Mermaid and PlantUML offer, how they are found again, or what they quote.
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
  within 1.5 CSS pixels of the drawn shape, the hand-drawn strokes counted; the one of a text of the scene, of the
  rectangle the scene gives; the one of the name of a frame, of the drawn name. Light and dark.
- **C2**: `test/core/comments/`, reading: for each type of the table, the element, id, ends, text and positions. A bound
  text gives the text of its container. No label, an empty one, one of spaces or of `\n` only, a label with `\n`, `\"`,
  `\u00e9` and an emoji. A frame with a name gives the name; with none, `null`, an empty or a blank one, its id. An arrow
  bound at both ends, at one, at none (`?` at each free end), and to a `line`. Nothing of "Never an element" is listed.
  An id that is missing or used twice gives no element, and the other elements stay.
- **C3**: `test/core/comments/`: the reader and `JSON.parse` agree on compact and indented scenes, a key written twice,
  `id`, `text` and `name` keys nested in `customData`, `files` and `appState`, and strings that look like JSON. Invalid
  JSON, another `type`, no `elements` list and 501 arrows give no element; 500 arrows do, with deleted ones on top.
- **C4**: cost: the characters read per character of source do not grow with the source, on hostile texts and on a
  scene with a 4 MiB picture (model: `flowchartSourceCost.test.ts`).
- **C5**: `test/core/comments/`, finding again:
  - a reworded label, a renamed frame, a moved element and an arrow connected elsewhere are found by their id;
  - G2: the element with the stored id is found when its stored word changed (a scene edited by hand), also when another
    element of the stored word has the stored text;
  - with the id gone, an arrow alone between its two connected ends is found, a box, a frame and an arrow with a label
    are found by their exact text, an arrow without a label whose end changed is not;
  - D2: with the id gone, an arrow with one or two `?` ends is found by its label. Without a label, or with a label that
    is gone, it is not found, also when the drawing holds exactly one other arrow with the same two ends;
  - a Mermaid and a PlantUML target, a message with a `?` end included, are found as before this change.
- **C6**: Chromium, for each type of the table, in a fence and in a file: it is outlined, picked, commented with the
  button and with the shortcut, and highlighted once saved. The text bound to a shape picks the shape, also where it is
  drawn outside it (G3). The label of an arrow picks the arrow. The drawn name of a frame picks the frame, a written, a
  cut and a default one (D4). A member of a `groupIds` group picks the member, a free text over a rectangle picks the
  text. A shape in a frame is picked before the frame, and its part cut by the frame offers nothing.
- **C7**: Chromium: a `line`, a `freedraw`, an embeddable and the empty background offer nothing, in a scene that offers
  other elements. A scene whose elements do not agree (a bound text its container does not name, a container that is
  deleted, a shape whose width and height are both 0, an arrow with fewer than two points) picks the right element or
  nothing, never another one.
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
- **C19**: visual, light and dark: a highlighted and a picked box, arrow and frame. The pictures are in the PR and show
  neither the username nor the home folder. The existing Excalidraw pictures (`test/visual/excalidrawScenarios.ts`) do
  not change.
- **C20**: the tests of CR-731 to CR-734 and of what they stand on pass. Only an assertion that an Excalidraw drawing
  offers nothing may change, and the PR says why for each.
- **C21**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass, and `docs/cfm/0.1/` has no change.
- **C22**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are word for word the approved
  ones and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C23**: `just check` before the push, then green CI at the same commit, or `just preflight`.
- **C24**: Chromium, D3, on a rectangle that contains two shapes and the arrow between them: a click on the line, near it
  within 6 pixels, and on its label picks the arrow; elsewhere in the rectangle, the rectangle; on one of the two shapes,
  also within 6 pixels of the arrow, that shape. An arrow that leaves the rectangle is not picked inside it. The same
  layout in a Mermaid flowchart picks what it picked before.
- **C25**: Chromium, the quote (D5): a box, a frame and an arrow with labels, a label on two lines, one with `\"` and
  `\u00e9`; an arrow whose ends are labelled and which has no label, one with an end without a label, one with a free
  end, one bound to a `line`; a box and a frame without a label. Each reads as "What the comment box quotes" says, when
  a comment is created and with **Set target**, and the stored text keeps its escapes. The quotes of Mermaid and
  PlantUML elements do not change.
- **C26**: the limit E2, in `test/core/comments/`: a label, a name, an id and an end id of 10 000 UTF-16 code units are
  offered and read back from the thread block; at 10 001, the element is not listed and the others are. The length is
  counted on the text as stored, escapes included, and an emoji counts for two. In Chromium, a label over the limit
  shows no outline and no button on its element.

## Questions for the Chief of Staff

1. **The owner's approval of the two texts of `StRS-MDOKFSTUDIO-REVIEW-002`** is still to come. The two texts of
   "Requirements" are the ones to show them, word for word. No other point is open.
