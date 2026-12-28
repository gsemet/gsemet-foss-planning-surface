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

Requirement ids are shortened: `REVIEW-NNN` is `SwRS-MDOKFSTUDIO-REVIEW-NNN`, `DIAG-NNN` is
`SwRS-MDOKFSTUDIO-DIAG-NNN`. `A1` to `A9`, `D1` to `D7`, `E1`, `E2` and `G1` to `G3` are the answers
`drawing-elements-A1` and so on, decided by the Fable advisor on 2026-12-28 for both formats.

## Goal

A reviewer reads a document that shows a draw.io diagram and wants to comment one box of it. Today only the whole
diagram can be commented.

After this change, the reviewer points at a box, an arrow or a group of the diagram, clicks it, presses **Comment** and
saves, exactly as on a Mermaid, PlantUML or Excalidraw diagram. It works for a diagram written in the document and for
one kept in a `.drawio` file. The thread is stored in the Markdown document. The source of the diagram and the
`.drawio` file are never changed. On the diagram of a file, a click beside the elements still opens the file.

## Decisions

1. **A1, forms.** Every form that draws a draw.io diagram offers its elements: the `drawio` fence, `{drawio}` with a
   body, `{drawio}`, `{figure}` and `{image}` with the path of a `.drawio` file, and an image link alone on its line.
   The exported pictures `.drawio.svg` and `.drawio.png` offer none. Only the page that is drawn counts: the one
   `:page:` names, else the first. The file is never written.
2. **A2, elements**, with the stored words `box`, `arrow` and `subgraph`:
   - a **box** is a vertex without child vertices, free text and image shapes included;
   - an **arrow** is any edge, connected or not; a click on its label picks it;
   - a **group** (`subgraph`) is a vertex with child vertices; its children win over it;
   - never an element: a layer, the cells `0` and `1`, a hidden cell, the page background;
   - a page with more than 500 arrows offers no element. Only the arrows that are elements count.
3. **D6, a label placed on an arrow.** A child vertex of an arrow whose style names `edgeLabel` picks its arrow and is
   never a box.
4. **G1, a group that draws nothing of its own** is never an element. A click inside it picks the member under the
   pointer.
5. **A3, stored target.** No new attribute.
   - `id` is the id of the cell, always stored, for an arrow too.
   - `from` and `to` are the ids of the connected cells. **D1**: an end connected to nothing is stored as `?`, at both
     ends.
   - The text is the label as the source writes it, else the id. **E2**: a blank label gives the id. `start` and `end`
     are the place of that text in the fence or in the file.
   - **E2**: when the label, the id or the id of an end is over 10 000 UTF-16 code units, the element offers nothing.
6. **Finding it again** follows the shipped rule of REVIEW-088, with two stated departures:
   - **D2**: an arrow with a `?` end whose id is gone is looked for by its label only, else "Target not found";
   - **G2**: the cell with the stored id stays the element, whatever its stored word is now (a box that became a
     group, for example).
7. **D3**: an arrow in reach wins over a box that contains its whole line. This is for Excalidraw and draw.io only.
8. **G3**: a click on the label of a box, drawn outside its shape, picks the box.
9. **D5, the quote of the comment box** is the label alone, its line breaks shown as spaces. An arrow quotes the labels
   of its two ends and its own. The id is quoted only where there is no label. The tags and escapes of draw.io are
   undone for the quote; the stored text stays as A3 says. **D6**: an arrow without a `value` quotes the text of its
   child label.
10. **A4, compressed pages.** A page stored compressed offers no element: its content is not written in the visible
    source. The comment goes on the whole diagram, as today.
11. **A5, the page is not stored.** The search runs in the page that the diagram of that rank draws. When `:page:`
    changes, the thread shows "Target not found". **D7**: it may instead find a cell with the same id or the same label
    in the new page; this is accepted and documented.
12. **A6, proof first.** Before the rest is coded, the coder proves in Chromium that the drawn picture gives the area of
    each element, and reports. See "Proof first".
13. **A7.** The CFM 0.2 specification, not published yet, is extended. No new version.
14. **A8.** draw.io is a change of its own, after Excalidraw. If the proof fails, draw.io may slip past 1.19.0, and
    Excalidraw ships.
15. **A9 and E1, the approved requirement.** The final wording is in "Requirements". It replaces the text of A9 and says
    "frame" for Excalidraw, never "group". It is **a draft until the owner approves it**.

D4 (the name of a frame) is about Excalidraw only.

**Carried over from CR-731 to CR-734**, unchanged:

16. One element per thread. Picking works in reading mode only. **Comment**, **Set target**, the badge, the reach of
    6 pixels around an arrow and every message stay as they are. The order stays box, arrow, innermost group, apart
    from D3. No new message.
17. An arrow whose id is gone and that is one of several between the same two connected ends, none with the stored text,
    is "Target not found". The nearest one is never taken instead.
18. A diagram file counts in the rank, also when it cannot be read.
19. In reading mode a click on an element of a diagram file picks it, or opens its thread. A click beside every
    element, or a Ctrl or Cmd click, opens the file.
20. A diagram file that changes, goes missing or is refused never makes an orphan nor an error: the element is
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
- **Labels of an arrow.** The label is the `value` of the arrow, or child vertices of the arrow, with the style
  `edgeLabel;…`. An arrow can have both, and several child labels.
- **One line.** A whole file can stand on one line, up to 5 MiB. A file can start with a byte order mark and use CRLF.
  Neither may move a stored position nor enter the stored text.
- **Compressed page.** The `<diagram>` holds text (deflate and base64) in place of a child element. One file can mix
  compressed and plain pages: only the drawn page decides.

### What the viewer does not draw

Read on 2026-12-28 in `vendor/drawio/viewer-static.min.js` (`validateCell`, `getVisibleTerminal`, `updateEdgeState`),
not run. C4 checks it.

- A hidden cell (`visible="0"`), and everything inside a hidden layer, a hidden parent or a collapsed group.
- An arrow with an end that names a cell without a visible state, even when that end has a point of its own: a hidden
  cell placed on a layer, a cell of a hidden layer, a cell inside a hidden group.
- An arrow with a free end that has no terminal point (`<mxPoint … as="sourcePoint"/>` or `as="targetPoint"`).

An arrow is drawn, up to the group, when its end names a cell inside a collapsed group, or a hidden cell inside a
visible group.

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
- **An arrow without a `value`** has its id as text, also when it has a child label. It then carries no label for the
  search: when its id is gone, and its ends too or one of them is `?`, it is not searched by text. `linkHasLabel` reads
  Mermaid links and cannot tell this; the Excalidraw change already decides it by "the stored text is not the id".
- `from` and `to` are what `source` and `target` write, also when they name a cell that is not an element, as in the
  Excalidraw change: an arrow drawn to a cell inside a collapsed group, or to a group that draws nothing of its own,
  keeps the id of that cell. An end without the attribute, or with an empty one, is `?`.
- A cell without an id in the source offers nothing. An id that two cells of the page share ties to neither, as for the
  other diagrams.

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
- **A group made with "Group" draws nothing** (`style="group"`): its shape is empty and has no area. It is not an
  element (G1).
- **The place of an HTML label comes from its inline styles**, and `layOut` (`diagramElements.ts`) removes every style
  before it measures. Free text did have a shape, of the size the source gives.

**What the proof must show**, in the real page bundle, within 1.5 CSS pixels of what is seen, in light and dark and at
two zoom levels:

- a box: plain, rounded, rotated, sketched, a stencil, an image shape, free text, a label larger than its shape, and
  the area of a label placed outside the shape (`labelPosition`, `verticalLabelPosition`);
- an arrow: straight, with corners, curved, not connected, wide (`shape=flexArrow`), and the area of its label, written
  in `value` and as an `edgeLabel` child;
- a group: titled, and collapsed;
- the members of a "Group" without a drawing of its own;
- a page saved with `adaptiveColors="none"` in a dark preview, which gets a light panel, and the border of 8.

**Limits on the way chosen.** The vendored viewer stays unedited. The page's security policy refuses a style written in
markup, so a label laid out again gets its styles through the style object, as `withinPolicy` does in
`drawioPreview.ts`. The way is otherwise the coder's choice: the drawer is the only place that has the laid out graph
and the picture together, so it can also write the areas into the picture it returns. The picture then looks the same
as before and still loads nothing, and a drawing kept in the cache keeps its areas.

## What changes, by area

### Core (`src/core/comments/`)

- **A reader of draw.io sources**, in a module of its own next to `flowchartSource.ts`: given the text and the wanted
  page, it lists the boxes, arrows and groups of that page with their ids, ends, text, positions and quote. It is pure:
  no DOM, no XML library, no viewer. The page and the host use the same one.
- It is a scan of the text, because the positions are needed. The scan of `src/page/modules/drawioStructure.ts` already
  passes over comments, CDATA, processing instructions and quoted `>`; core cannot import the page, so what both need
  moves to core rather than being written twice.
- **It must agree with the drawing.** An element that the viewer does not draw is not listed: see "What the viewer does
  not draw". A group whose children are all hidden is still a group.
- **A group that draws nothing of its own (G1)** is one without a label, and whose style gives no line, no fill and no
  image. The style can say it by a name: `group` and `text` have neither line nor fill in the theme the drawer uses
  (`default-style2`). The group is not listed; its members are.
- **An `edgeLabel` child (D6)** is not listed. Another vertex placed on an arrow, without that style, is a box (A2).
- **A source it cannot read in full gives no element at all**: XML that is not well formed, a document type
  declaration, another root element, a compressed page, a page that does not exist. A source with a document type can be
  drawn all the same: the reader does not follow what it may declare.
- Its cost grows with the length of the source, not faster. A drawn page with more than 500 arrows gives no element.
  An arrow that is not an element (not drawn, without an id, with a shared id, over the limit of E2) does not count.
- **The page rule is written once.** `pickPage` in `drawioPreview.ts` takes the exact name first, then the number from
  1, else the first page when none is asked. The reader and the drawer share that rule. A bare `<mxGraphModel>` is its
  one page whatever `:page:` asks, as the drawer does today.
- **`:page:` reaches the search.** `writtenDiagram` (`inFileSource.ts`) gives only the kind and the source. It must
  also give the page asked, read as the render reads it (`:page:` without a value is ignored; on `{figure}`, `{image}`
  and an image link the first page is drawn).
- **`findDiagramTarget` (`diagramTarget.ts`)** and the checks on the kind accept draw.io. D2 and G2 come with the
  Excalidraw change and apply here too, by the kind of the diagram: PlantUML also stores a `?`, and its rule does not
  change. With G2, what the host posts to the page names the element with the word it has now, so that it is
  highlighted; the stored target does not change.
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
  page of `data-diagram-options`, and are kept by kind, page and source. An arrow in reach, or whose label is under the
  pointer, wins over a box that contains its whole line (D3): the Excalidraw change brings this order, and it applies
  to draw.io.
- **`diagramElements.ts`**: finds a draw.io element in the drawing by its id, as "Proof first" settles it. What is
  about draw.io goes in its own module. A box also answers on the area of its label drawn outside the shape (G3), and an
  arrow on the area of each of its `edgeLabel` children (D6).
- **`diagramPick.ts`**: the click table below. The outline, the highlight and the buttons are those of the base.
- **The quote of the comment box (D5)**, given as text, never as HTML:
  - a box or a group quotes its label: `&lt;b&gt;Review&lt;/b&gt;&lt;br&gt;today` reads "Review today". The tags of a
    label are undone only when its style has `html=1`: in the others, the drawing shows them as written;
  - an arrow quotes the label of its start, its own label and the label of its end, in that order. The start and the
    end can be cells that are not elements. An end connected to nothing reads `?`;
  - the id stands only where there is no label, a label that shows no text included (a picture alone);
  - an arrow without a `value` quotes the text of its `edgeLabel` child; of several, the first
    in the source that shows a text.
- Size limit of 800 lines per file: `commentCompose.ts`, `commentThreads.ts` and `src/session/features/comments.ts` are
  close to it. They get no new behaviour, and the size baseline does not grow.

### A click on a draw.io diagram in reading mode

For a diagram of a `.drawio` file. "No comment offered" is a preview that cannot write, a comment box already open, or
a save in flight.

| Click | On an element without a thread | On an element with a thread | Beside every element |
| --- | --- | --- | --- |
| plain, comments offered | picks it; the file does not open | opens its thread; the file does not open | opens the file |
| Ctrl or Cmd | opens the file | opens the file | opens the file |
| plain, comments hidden or turned off | opens the file | opens the file (no highlight shows) | opens the file |
| plain, no comment offered | opens the file | on its highlight, opens its thread; the file does not open | opens the file |

A click inside a group that draws nothing of its own, on none of its members, is a click beside every element, unless
another element is under it.

A diagram written in the document picks and opens threads in the same way; a click beside every element shows its
source lines, as today. Edit mode does not change.

### Still not offered

- A compressed page, and a page with more than 500 arrows.
- A diagram whose source has a document type declaration (`<!DOCTYPE …>`), also when it is drawn.
- A diagram that failed to draw, a refused file, a missing page.
- `.drawio.svg` and `.drawio.png` pictures, and charts.
- Included content, a `.drawio` file named by an included document too.
- The old side of a comparison, edit mode, a preview that cannot write.

draw.io diagrams are drawn by the same viewer on every host, in Restricted Mode too, with no setting: the result does
not depend on a default nor on the host.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a change") first.

- **`StRS-MDOKFSTUDIO-REVIEW-002`** (approved). Two authored texts change, word for word, and no other. They replace
  those of the Excalidraw change and are **a draft until the owner approves them** (question 1):
  - in "Rationale and constraints", the line that starts with "Selections in diagrams":

    > Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or
    > a group of a Mermaid or PlantUML box-and-arrow diagram, a shape, an arrow or a frame of an Excalidraw drawing, or
    > a shape, an arrow or a group of a draw.io drawing comments on that element, and a selection inside one code block
    > comments on that exact passage, the source left unchanged in both cases.

  - in "Main paths", path S1, step 1, the text of the option `SwRS-MDOKFSTUDIO-REVIEW-091 (nominal)`:

    > the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, a shape, an arrow or
    > a frame of an Excalidraw drawing, or a shape, an arrow or a group of a draw.io drawing, and a Comment button
    > appears beside it

  `approved_by` and `approved_at` are set again, the PR lists both texts under "Approved requirements changed", and the
  owner's review is requested on the PR.
- **REVIEW-087 to REVIEW-092**: draw.io beside the other kinds: what is an element, the ids, ends and texts, the drawn
  page, compressed pages, the 500 arrows, the quote. **REVIEW-088** states the two departures, D2 and G2, for draw.io,
  each with its check, and D7.
- **REVIEW-084 and -085**: only where the base names the kinds.
- **DIAG-036** (a click on a diagram file): its normative sentence, `description`, S1 and the sentence on the kinds.
- **DIAG-038 to DIAG-041** (how draw.io is drawn): only when the drawer writes something new into the picture.
- **`StRS-MDOKFSTUDIO-DIAG-007`** (proposed), path S3, step 1: the case for an element of a file also names draw.io.
  Its use case diagram stays in agreement.
- A new SwRS is made with `okfreq new` only where none fits, for example to read the elements of a draw.io source.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation

- `docs/cfm/0.2/index.md`, section "An element of a diagram": draw.io, its forms, what is an element and what is not (a
  group without a drawing of its own, a label placed on an arrow), wrapped cells, the ids and texts, the `?` of an end
  connected to nothing, how the element is found again (D2, G2), the drawn page, compressed pages; one example with its
  result in `test/core/render/cfm-spec-examples/0.2.json`; the sentences that list the kinds and the list of what 0.2
  does not define. The version stays "0.2, draft"; `docs/cfm/0.1/` does not change.
- `docs/user/drawio.md`:
  - "Clicks" says what a click on an element does;
  - "Pages" says that a compressed page offers no element, and that a comment on an element is searched in the page
    shown: after a change of `:page:` it can show "Target not found", or land on a cell of the new page that has the
    same id or the same label, as in a copied page (D7);
  - it says that a file with a document type declaration is drawn but offers no element.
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
- Comments on a layer, on the page or on its background, on a group without a drawing of its own, and several elements
  in one thread.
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
  outside the basic plane, an empty and a blank label, several layers with other ids. An arrow connected at both ends,
  at one and at none has `?` where nothing is connected; one drawn to a cell inside a collapsed group keeps the id of
  that cell. A vertex on an arrow without the `edgeLabel` style is a box. No stored text holds a carriage return.
- **C3**: `test/core/comments/`: nothing is listed for layers, a hidden cell, the cells of a hidden layer or parent,
  the children of a collapsed group, a cell without an id, an id shared by two cells, an `edgeLabel` child, a group that
  draws nothing of its own (its members are listed), an arrow whose end has no visible state, with and without a point
  of its own, an arrow with a free end without a terminal point, and a label, an id or the id of an end over 10 000
  UTF-16 code units (10 000 is listed). A group whose children are all hidden is still a group. A compressed page, a
  source cut short, a document type and a missing page give no element; a plain page beside a compressed one gives its
  own.
- **C4**: Chromium: for the draw.io files of `test/page/drawioScenes.ts`, those of the visual fixtures and one file that
  holds each case of "What the viewer does not draw" and of G1, the elements the reader lists are the ones the viewer
  draws, no more and no less, apart from the other refusals of C3. Among the groups of that file: `style="group"`, a
  `text` style without a label, a `group` style with a label, one with a line set back.
- **C5**: `test/core/comments/`, the search: a moved and a relabelled element are found by their id; a changed id by
  the ends, then by the label; an arrow without a `value` whose id and ends are gone is not found; several arrows
  between the same ends follow decision 17. An arrow with a `?` end whose id is gone is found by its label; without a
  label it is not found, also when one other arrow has the same ends (D2). A PlantUML arrow with a `?` end is found as
  before this change.
- **C6**: `test/core/comments/`, the cost, on the model of `flowchartSourceCost.test.ts`: the characters read per
  character of source do not grow, for a file on one line, nested groups and hostile XML. 500 arrows offer their
  elements, 501 offer none, counted on the drawn page only; 500 with hidden and undrawn arrows on top still offer.
- **C7**: Chromium, each form of A1: a box, an arrow (on its line and on its label) and a group are outlined, picked,
  commented and highlighted once saved, each on the cell the source names. A child wins over its group. Free text, an
  image shape, a wrapped cell and an arrow that is not connected are picked.
- **C8**: `test/session/`, each form of A1: the create writes the markers and the thread block in the Markdown document
  only, one undo removes them, the source of the diagram and the bytes of the file do not change. **Set target**
  changes the `<target>` element alone, also on a thread around the whole diagram.
- **C9**: pages, on the page and in the host: a page asked by name, by number, a name that is a number, none, and
  `:page:` without a value give the elements of the page drawn. A bare `<mxGraphModel>` gives its elements whatever
  `:page:` asks. Two directives show two pages of one file that use the same ids: each thread is on its own page.
  `:page:` changed to a page without that id and label gives "Target not found", and the element is back with the first
  page; changed to a page with the same id, or with the same label only, it gives that cell (D7).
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
- **C13**: Chromium, each case of "Still not offered" shows no outline and no button, a diagram that is drawn from a
  source with a document type included. The Markdown copy and the HTML export are the same with and without a picked and
  a highlighted element. No security policy violation is reported.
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
- **C21**: G2, in `test/core/comments/` and in Chromium: a commented box that gets a child vertex, and a commented group
  that loses its last one, are still found by their id and highlighted, also when another element has the stored word
  and the stored text. The stored target does not change. The test carries the marker of REVIEW-088.
- **C22**: the quote, in `test/core/comments/` for its text and in Chromium for the comment box: a plain label, one with
  tags, escapes and each form of line break, a label with tags and without `html=1`, no label, a label that is a picture
  alone, a group, an arrow with and without a `value`, one with an `edgeLabel` child, one with a `?` end. The stored
  text of each stays as the source writes it. A hostile label (`HOSTILE_FILE` of `drawioScenes.ts`) runs nothing.
- **C23**: Chromium, what a click picks: an arrow inside a large rectangle without children is picked on its line, and
  the rectangle beside it; an arrow that only crosses a box leaves the box first (D3). A click on a label drawn below
  its shape picks the box (G3). A click on each `edgeLabel` child picks its arrow (D6). Inside a group that draws
  nothing of its own, a member is picked, and the space between the members offers nothing (G1).

## Questions for the Chief of Staff

1. **The wording of `StRS-MDOKFSTUDIO-REVIEW-002`** is final for the advisor and still a draft for the owner. The two
   texts of "Requirements" are the ones to show them. The work can start before the answer; the PR cannot be ready
   without it.
