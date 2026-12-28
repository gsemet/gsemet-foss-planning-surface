# Comment an element of a draw.io diagram

Short name: `drawio-elements`. Repository: `markdown-okf-schema-studio`. Destination: batch-16, release 1.19.0.

Order, each change stacked on the one before:

1. CR-731 (`diagram-elements`), "the Mermaid types change": sequence, class, state and ER diagrams, after CR-717
   (Mermaid 13).
2. CR-732 (`mmd-elements`), "the `.mmd` change": elements of a diagram kept in a file. It also comes after CR-728
   (`comment-threads-off-the-host-thread`).
3. CR-733 (`plantuml-elements`), "the PlantUML change".
4. CR-734 (`puml-elements`): PlantUML files.
5. `comment-an-element-of-a-draw-io-or-excal` (`drawing-elements`), "the Excalidraw change": Excalidraw drawings,
   written in the document or kept in a file. **Its branch is the base of this change.**
6. This change: draw.io diagrams, written in the document or kept in a file.

Code read at `origin/main` `adea5c41`, before all of them. What they deliver is taken from their grills and
specifications, not from their code. **Read that code first**, and use its names and places where this text differs.
The Excalidraw change has open questions too; question 1 below asks whether their answers hold here.

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`.

## Goal

A reviewer reads a document that shows a draw.io diagram and wants to comment one box of it. Today only the whole
diagram can be commented.

After this change, the reviewer points at a box, an arrow or a group of the diagram, clicks it, presses **Comment** and
saves, exactly as on a Mermaid, PlantUML or Excalidraw diagram. It works for a diagram written in the document and for
one kept in a `.drawio` file. The thread is stored in the Markdown document. The source of the diagram and the
`.drawio` file are never changed. On the diagram of a file, a click beside the elements still opens the file.

## Decisions

A1 to A9 are `drawing-elements-A1` to `-A9`, decided by the Fable advisor on 2026-12-28; they hold here for draw.io.

1. **A1, forms.** Every form that draws a draw.io diagram offers its elements: the `drawio` fence, `{drawio}` with a
   body, `{drawio}`, `{figure}` and `{image}` with the path of a `.drawio` file, and an image link alone on its line.
   The exported pictures `.drawio.svg` and `.drawio.png` offer none. Only the page that is drawn counts: the one
   `:page:` names, else the first. The file is never written.
2. **A2, elements**, with the stored words `box`, `arrow` and `subgraph`:
   - a **box** is a vertex without child vertices, free text and image shapes included;
   - an **arrow** is any edge, connected or not; a click on its label picks it;
   - a **group** (`subgraph`) is a vertex with child vertices; its children win over it;
   - never an element: a layer, the cells `0` and `1`, a hidden cell, the page background;
   - a page with more than 500 arrows offers no element.
3. **A3, stored target.** No new attribute.
   - `id` is the id of the cell, always stored, for an arrow too.
   - `from` and `to` are the ids of the connected cells. An end that is not connected takes the outside sign of the
     PlantUML change. That change has three signs, `[`, `]` and `?`: which one is open (question 1).
   - The text is the label as the source writes it, else the id. `start` and `end` are the place of that text in the
     fence or in the file.
   - The element is found again by the shipped rule of REVIEW-088.
4. **A4, compressed pages.** A page stored compressed offers no element: its content is not written in the visible
   source. The comment goes on the whole diagram, as today.
5. **A5, the page is not stored.** The search runs in the page that the diagram of that rank draws. When `:page:`
   changes, the thread shows "Target not found" (see question 3).
6. **A6, proof first.** Before the rest is coded, the coder proves in Chromium that the drawn picture gives the area of
   each element, and reports. See "Proof first".
7. **A7.** The CFM 0.2 specification, not published yet, is extended. No new version.
8. **A8.** draw.io is a change of its own, after Excalidraw. If the proof fails, draw.io may slip past 1.19.0, and
   Excalidraw ships.
9. **A9, the approved requirement.** The new wording is given in "Requirements". It is **a draft until the owner
   approves it**.

**Carried over from CR-731 to CR-734**, unchanged:

10. One element per thread. Picking works in reading mode only. **Comment**, **Set target**, the badge, the order box,
    arrow, innermost group, the reach of 6 pixels around an arrow and every message stay as they are. No new message.
11. An arrow whose id is gone and that is one of several between the same two ends, none with the stored text, is
    "Target not found". The nearest one is never taken instead.
12. A diagram file counts in the rank, also when it cannot be read.
13. In reading mode a click on an element of a diagram file picks it, or opens its thread. A click beside every
    element, or a Ctrl or Cmd click, opens the file.
14. A diagram file that changes, goes missing or is refused never makes an orphan nor an error: the element is
    followed, or the thread shows "Target not found".

## What a draw.io source holds

A `<mxfile>` holds `<diagram>` pages, each with one `<mxGraphModel>`; a source can also be one bare `<mxGraphModel>`,
which is one page. A model is a flat list of cells tied by `parent`:

```xml
<mxGraphModel><root>
  <mxCell id="0"/><mxCell id="1" parent="0"/>
  <mxCell id="box" value="Review" vertex="1" parent="1">…</mxCell>
  <mxCell id="done" value="Done" vertex="1" parent="1">…</mxCell>
  <mxCell id="flow" edge="1" parent="1" source="box" target="done">…</mxCell>
</root></mxGraphModel>
```

- **Layers.** The cell without a parent is the root; its children are the layers. They are usually `0` and `1`, but a
  file can hold more layers, with other ids. They are recognised by their place, not by their id.
- **Wrapped cells.** A cell with custom data is written `<UserObject label="…" id="…"><mxCell …/></UserObject>`, or
  `<object …>`. The id and the label are then on the wrapper, and the label is in `label`, not in `value`.
- **Labels** are attribute values. HTML labels are escaped: `&lt;b&gt;Review&lt;/b&gt;`. A line break can be `&#10;`,
  `&lt;br&gt;` or a real one. The attribute can use `"` or `'`, and can stand before or after `id`.
- **One line.** A whole file can stand on one line, up to 5 MiB. A file can start with a byte order mark and use CRLF.
  Neither may move a stored position nor enter the stored text.
- **Compressed page.** The `<diagram>` holds text (deflate and base64) in place of a child element. One file can mix
  compressed and plain pages: only the drawn page decides.

### What is stored

For the source above, a comment on the box and one on the arrow store:

```text
<target kind="diagram" diagram="1" element="box" id="box" start="3:27" end="3:32">
Review
</target>
```

```text
<target kind="diagram" diagram="1" element="arrow" id="flow" from="box" to="done" start="5:15" end="5:18">
flow
</target>
```

- The text is the run of characters between the quotes, with its XML escapes kept. The thread block then escapes it as
  it does any target: `&lt;b&gt;` is written `&amp;lt;b&amp;gt;`.
- `id`, `from` and `to` are the ids themselves, their XML escapes undone.
- A label that is absent, empty or blank gives the id as text, at the place of the `id` attribute.
- An arrow without a label has its id as text, so it carries no label for the rule of REVIEW-088: when its id and its
  ends are gone, it is not searched by text. `linkHasLabel` reads Mermaid links and cannot tell this; the Excalidraw
  change already decides it by "the stored text is not the id".
- `from` and `to` are what `source` and `target` write, also when they name a cell that is not an element (a hidden
  one), as in the Excalidraw change. Only an end without the attribute, or with an empty one, takes the outside sign.
- An element that the format cannot hold offers nothing: a cell without an id in the source, or a text or an id over
  10 000 UTF-16 code units (a label with a picture inside it, for example).
- An id that two cells of the page share ties to neither, as for the other diagrams.

## Proof first

This is the first step of the work (A6). The coder reports its result before going on. If an area cannot be given for
one of the shapes below, the coder stops and reports which (A8).

**What a first look shows.** The page bundle built in the repository was run once in Chromium on a small diagram, on
2026-12-28. It is a hint, not the proof:

- The picture already names the cells: the viewer puts each drawn cell in a `<g data-cell-id="…">`, nested as the
  cells are, layers included. A wrapped cell has the id of its wrapper. A hidden cell, and a child of a collapsed
  group, have no `<g>`.
- **The box of the whole `<g>` is wrong.** An HTML label is a `foreignObject` of 100 % by 100 %, so the box of a
  labelled cell is the whole picture. The first `<g>` inside it, which holds the shape alone, gave a plausible area for
  rounded, rotated, sketched, wrapped and nested boxes, for a titled group and for the lines of the arrows.
- **A group made with "Group" draws nothing** (`style="group"`): its shape is empty and has no area.
- **The place of an HTML label comes from its inline styles**, and `layOut` (`diagramElements.ts`) removes every style
  before it measures. Free text did have a shape, of the size the source gives.

**What the proof must show**, in the real page bundle, within 1.5 CSS pixels of what is seen, in light and dark and at
two zoom levels:

- a box: plain, rounded, rotated, sketched, a stencil, an image shape, free text, a label larger than its shape;
- an arrow: straight, with corners, curved, not connected, wide (`shape=flexArrow`), and the area of its label;
- a group: titled, collapsed, and a "Group" without a drawing of its own, whose area is the one draw.io gives it, else
  the one around its children;
- a page saved with `adaptiveColors="none"` in a dark preview, which gets a light panel, and the border of 8.

**Limits on the way chosen.** The vendored viewer stays unedited. The page's security policy refuses a style written in
markup, so a label laid out again gets its styles through the style object, as `withinPolicy` does in
`drawioPreview.ts`. The way is otherwise the coder's choice: the drawer is the only place that has the laid out graph
and the picture together, so it can also write the areas into the picture it returns. The picture then looks the same
as before and still loads nothing, and a drawing kept in the cache keeps its areas.

## What changes, by area

### Core (`src/core/comments/`)

- **A reader of draw.io sources**, in a module of its own next to `flowchartSource.ts`: given the text and the wanted
  page, it lists the boxes, arrows and groups of that page with their ids, ends, text and positions. It is pure: no
  DOM, no XML library, no viewer. The page and the host use the same one.
- It is a scan of the text, because the positions are needed. The scan of `src/page/modules/drawioStructure.ts` already
  passes over comments, CDATA, processing instructions and quoted `>`; core cannot import the page, so what both need
  moves to core rather than being written twice.
- **It must agree with the drawing.** An element that the viewer does not draw is not listed: a hidden cell, a cell in
  a hidden layer or a hidden parent, a child of a collapsed group. A group whose children are all hidden is still a
  group.
- **A source it cannot read in full gives no element at all**: XML that is not well formed, a document type
  declaration, another root element, a compressed page, a page that does not exist.
- Its cost grows with the length of the source, not faster. A drawn page with more than 500 arrows gives no element.
- **The page rule is written once.** `pickPage` in `drawioPreview.ts` takes the exact name first, then the number from
  1, else the first page when none is asked. The reader and the drawer share that rule.
- **`:page:` reaches the search.** `writtenDiagram` (`inFileSource.ts`) gives only the kind and the source. It must
  also give the page asked, read as the render reads it (`:page:` without a value is ignored; on `{figure}`, `{image}`
  and an image link the first page is drawn).
- `findElements` and the search (`diagramTarget.ts`) accept the draw.io kind.
- A result kept for a source also depends on the page asked: two directives can show two pages of one file.

### Host and worker (`src/session/`, `src/node-services/`)

- The machinery of the `.mmd` change serves `.drawio` files: listing the threads, checking a new comment, planning
  **Set target**, and following an element when the file changed while the box was open.
- The file is read as that change reads one, and in no other way: under the rules of the render, in the Node worker,
  through the file queries of the web worker, or on the host without a worker.
- The markers go around the top-level block that shows the diagram. The file is not written, and its bytes do not
  change.
- While the comment box is open: an element that only moved is saved at its new place; one whose text, id or ends
  changed writes nothing, keeps the typed text and shows the shipped alert with **Select again**. A `:page:` changed
  meanwhile is judged by the new page.

### Page (`src/page/modules/`)

- **`diagramHit.ts`**: the kind check of `read` accepts `drawio`; the elements come from the reader of core, with the
  page of `data-diagram-options`, and are kept by kind, page and source.
- **`diagramElements.ts`**: finds a draw.io element in the drawing by its id, as "Proof first" settles it. What is
  about draw.io goes in its own module.
- **`diagramPick.ts`**: the click table below. The outline, the highlight and the buttons are those of the base.
- **The quote of the comment box**: see question 1. A cell id is made by draw.io and means nothing to a reader
  (`WIyWlLk6GJQsqaUBKTNV-3`), and an HTML label is full of escapes.
- Size limit of 800 lines per file: `commentCompose.ts` (792), `commentThreads.ts` (788) and
  `src/session/features/comments.ts` (762) get no new behaviour, and the size baseline does not grow.

### A click on a draw.io diagram in reading mode

For a diagram of a `.drawio` file. "No comment offered" is a preview that cannot write, a comment box already open, or
a save in flight.

| Click | On an element without a thread | On an element with a thread | Beside every element |
| --- | --- | --- | --- |
| plain, comments offered | picks it; the file does not open | opens its thread; the file does not open | opens the file |
| Ctrl or Cmd | opens the file | opens the file | opens the file |
| plain, comments hidden or turned off | opens the file | opens the file (no highlight shows) | opens the file |
| plain, no comment offered | opens the file | on its highlight, opens its thread; the file does not open | opens the file |

A diagram written in the document picks and opens threads in the same way; a click beside every element shows its
source lines, as today. Edit mode does not change.

### Still not offered

- A compressed page, and a page with more than 500 arrows.
- A diagram that failed to draw, a refused file, a missing page.
- `.drawio.svg` and `.drawio.png` pictures, and charts.
- Included content, a `.drawio` file named by an included document too.
- The old side of a comparison, edit mode, a preview that cannot write.

draw.io diagrams are drawn by the same viewer on every host, in Restricted Mode too, with no setting: the result does
not depend on a default nor on the host.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved). Two authored texts change, and no other. In both, "or of an Excalidraw
  drawing" of the Excalidraw change becomes "or of a draw.io or Excalidraw drawing" (A9, **draft until the owner
  approves it**):
  - in "Rationale and constraints", the line that starts with "Selections in diagrams":

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow
    > or a group of a Mermaid or PlantUML box-and-arrow diagram, or of a draw.io or Excalidraw drawing, comments on
    > that element, and a selection inside one code block comments on that exact passage, the source left unchanged
    > in both cases.

  - in "Main paths", path S1, step 1:

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or of a draw.io or
    > Excalidraw drawing, and a Comment button appears beside it

  `approved_by` and `approved_at` are set again, the PR lists both texts under "Approved requirements changed", and the
  owner's review is requested on the PR.
- **REVIEW-087 to REVIEW-092**: draw.io beside the other kinds: what is an element, the ids, ends and texts, the drawn
  page, compressed pages, the 500 arrows.
- **REVIEW-084 and -085**: only where the base names the kinds.
- **DIAG-036** (a click on a diagram file): its normative sentence, `description`, S1 and the sentence on the kinds.
- **DIAG-038 to DIAG-041** (how draw.io is drawn): only when the drawer writes something new into the picture.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed), path S3, step 1: the case for an element of a file also names draw.io.
  Its use case diagram stays in agreement.
- A new SwRS is made with `okfreq new` only where none fits, for example to read the elements of a draw.io source.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`, section "An element of a diagram": draw.io, its forms, what is an element, wrapped cells, the
  ids and texts, an end that is not connected, the drawn page, compressed pages; one example with its result in
  `test/core/render/cfm-spec-examples/0.2.json`; the sentences that list the kinds and the list of what 0.2 does not
  define. The version stays "0.2, draft"; `docs/cfm/0.1/` does not change.
- `docs/user/drawio.md`: "Clicks" says what a click on an element does; "Pages" says that a compressed page offers no
  element, and that a comment on an element is searched in the page shown.
- `docs/user/review-comments.md`: the section on elements of a diagram, with an example of what the file holds.
- `skills/writing-for-markdown-okf-schema-studio/`: the Review row and the "Review threads" sentence of `SKILL.md`, and
  `references/examples.md`. `skills/review/SKILL.md`: the paragraph on `<target kind="diagram">`; it is at its limit of
  160 lines, so reword it, do not extend it.
- `.agents/glossary/common.md`: "Diagram element".
- `CHANGELOG.md`, `## Unreleased`: one `feat` line.

## Out of scope

- Excalidraw (the change below), and any change to Mermaid or PlantUML.
- Reading the elements of a compressed page, or offering to save it without compression.
- Storing the page in the target, or any new attribute.
- Comments on a layer, on the page or on its background, and several elements in one thread.
- Writing in a `.drawio` file, or showing the threads when that file is opened alone.
- Reading the diagram inside a `.drawio.svg` or `.drawio.png`, `.dio` files, updating the vendored viewer.
- Picking in edit mode or with the keyboard; a new CFM version; a feature clip.

## Evidence

A check that guards a shipped file reads that file at the head under test, not a copy. "Chromium" is the real page
bundle with the shipped viewer, in the headless browser of `test/page/`. Each behaviour has a test that fails before
the change.

- **C1**: the proof of "Proof first", in Chromium, reported before the rest is coded: the area of each listed shape is
  within 1.5 CSS pixels of the drawn one, in light and dark, at two zoom levels. It stays as a test, which fails when
  an element is missing.
- **C2**: `test/core/comments/`: the reader gives the element, id, ends, text and positions for: a bare
  `<mxGraphModel>`, a `<mxfile>` of several pages, a file on one line, CRLF, a byte order mark, comments and CDATA,
  either quote, attributes in any order, `UserObject` and `object`, HTML labels, a label on several lines, characters
  outside the basic plane, an empty label, several layers with other ids. No stored text holds a carriage return.
- **C3**: `test/core/comments/`: nothing is listed for layers, a hidden cell, the cells of a hidden layer or parent,
  the children of a collapsed group, a cell without an id, a text over the limit. A compressed page, a source cut
  short, a document type and a missing page give no element; a plain page beside a compressed one gives its own.
- **C4**: Chromium: for the draw.io files of `test/page/drawioScenes.ts` and of the visual fixtures, the elements the
  reader lists are the ones the viewer draws, no more and no less, apart from the refusals of C3.
- **C5**: `test/core/comments/`, the search: a moved and a relabelled element are found by their id; a changed id by
  the ends, then by the label; an arrow without a label whose id and ends are gone is not found; several arrows between
  the same ends follow decision 11; an arrow with an end that is not connected is stored and found as question 1
  settles it.
- **C6**: `test/core/comments/`, the cost, on the model of `flowchartSourceCost.test.ts`: the characters read per
  character of source do not grow, for a file on one line, nested groups and hostile XML. 500 arrows offer their
  elements, 501 offer none, counted on the drawn page only.
- **C7**: Chromium, each form of A1: a box, an arrow (on its line and on its label) and a group are outlined, picked,
  commented and highlighted once saved, each on the cell the source names. A child wins over its group. Free text, an
  image shape, a wrapped cell and an arrow that is not connected are picked.
- **C8**: `test/session/`, each form of A1: the create writes the markers and the thread block in the Markdown document
  only, one undo removes them, the source of the diagram and the bytes of the file do not change. **Set target**
  changes the `<target>` element alone, also on a thread around the whole diagram.
- **C9**: pages, on the page and in the host: a page asked by name, by number, a name that is a number, none, and
  `:page:` without a value give the elements of the page drawn. Two directives show two pages of one file that use the
  same ids: each thread is on its own page. `:page:` changed to a page without that id and label gives "Target not
  found", and the element is back with the first page.
- **C10**: `test/session/`, the file changes and the document does not: a moved element is followed, a deleted one is
  "Target not found" and is found again when it comes back; a missing, a refused and an over-budget file, and a page
  that becomes compressed, give "Target not found", no orphan and no error. While the box is open: a moved element is
  saved at its new place, a changed one writes nothing and keeps the typed text.
- **C11**: C8 and C10 give the same results in the Node worker, in the web worker with its file queries answered by the
  host, and on the host without a worker. The rank is the same on the page and in the host, with Mermaid, PlantUML,
  Excalidraw and draw.io diagrams mixed between two markers, written and in files.
- **C12**: Chromium, every cell of the click table on a `.drawio` file, and the same clicks on a diagram of the
  document. `test/page/drawioClick.test.ts` clicks the middle of a drawing of two boxes, which is on its arrow: its
  reading mode clicks move beside every element, and keep what they check. Its edit mode cases do not change.
- **C13**: Chromium, each case of "Still not offered" shows no outline and no button. The Markdown copy and the HTML
  export are the same with and without a picked and a highlighted element. No security policy violation is reported.
- **C14**: real VS Code (`test/integration/realInput/`, called from its `run.ts`): with the mouse, a box of a `.drawio`
  file is commented; the file does not open and keeps its bytes; the document holds the target; one undo removes it.
  `gh workflow run ci.yml --ref <branch> -f heavy=true` is green before the PR is ready.
- **C15**: visual, light and dark: a picked and a highlighted box, arrow and group of a draw.io diagram. The pictures
  are in the PR and show neither the username nor the home folder. The existing draw.io pictures do not change.
- **C16**: `test/page/drawioPage.test.ts`, `drawioCsp.test.ts`, `drawioExport.test.ts` and the tests of the changes
  below this one pass. Only an assertion that draw.io offers nothing may change, and the PR says why for each.
- **C17**: `cfmSpecExamples.test.ts` and `writingSkill.test.ts` pass, and `docs/cfm/0.1/` has no change.
- **C18**: `just requirements-lint` passes; the two texts of `StRS-MDOKFSTUDIO-REVIEW-002` are those the owner approved,
  word for word, and no other authored text of it changed; each changed SwRS has its source and test markers.
- **C19**: the path S3 of `StRS-MDOKFSTUDIO-DIAG-007` is walked with a `.drawio` file too, in
  `test/walks/diagrams.test.ts` and `test/integration/acceptance/diagrams.acceptance.ts`: a click on an element shows
  **Comment** and the file stays closed, a click beside every element opens it.
- **C20**: `just check` before the push, then green CI at the same commit, or `just preflight`.

## Questions for the Chief of Staff

1. **Do the answers to four questions of the Excalidraw specification hold here?** Recommended: yes, one answer for
   both formats.
   - Its question 1, the sign of an end connected to nothing: it proposes `?` for both ends. It is a stored format.
   - Its question 2, an arrow with such an end whose id is gone: it proposes to look for it by its label only.
   - Its question 3, an arrow inside a large rectangle can never be picked, as a box comes first: it proposes that an
     arrow in reach wins over a box that contains its whole line. A draw.io diagram can use a rectangle as a zone too.
   - Its question 5, what the comment box quotes: it proposes the labels, and the id only without a label. In draw.io a
     label can also hold HTML: quoted as the source writes it, a box reads
     `WIyWlLk6GJQsqaUBKTNV-3 &lt;b&gt;Review&lt;/b&gt;`. Recommended here: "Review", its tags and escapes undone. The
     stored text stays as A3 says.
2. **Is a label placed on an arrow a box?** draw.io can store a label of an arrow as a child vertex of that arrow
   (`style="edgeLabel…"`). Read literally, A2 makes it a box of its own, while it also says that the label of an arrow
   picks the arrow. Recommended: it picks its arrow and is never a box; the stored text stays the arrow's own `value`,
   else its id.
3. **Another page can hold the same id.** A5 says that a changed `:page:` gives "Target not found". As the page is not
   stored, the rule of REVIEW-088 finds a cell of the same id, or of the same label, in the new page (a copied page,
   for example). Recommended: accept it, and say so in the documentation; the other way is a new attribute, which A3
   excludes. C9 is written for this.
4. **The wording of `StRS-MDOKFSTUDIO-REVIEW-002`** (A9) is a draft until the owner approves it. The two texts of
   "Requirements" are the ones to show them.
