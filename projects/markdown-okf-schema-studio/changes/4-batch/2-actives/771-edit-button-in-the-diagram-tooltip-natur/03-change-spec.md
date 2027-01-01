# Edit button in the diagram tooltip, natural in-place label editing

## Goal

In the preview, a reader who picks a box or a labelled arrow of a Mermaid diagram sees how to edit its
text: the tooltip offers **Edit** next to **Comment**, with the hint "Double-click to edit". While they
type, the text looks like the label of the diagram, in its place, instead of a form field laid over it.

The change ships in batch-16. It builds on the label edit of pull requests 914 and 938. Only the way in and
the look of the field change: the keys, the refusals and what is written to the source stay as they are.

## What exists today

- The "tooltip" is the **Comment** button of `src/page/modules/diagramPick.ts` (`paintButton`). It shows
  after a **click** on an element without a thread. Hovering shows only a dotted outline.
- A double-click opens the field of `src/page/modules/diagramTextEdit.ts`: a one-line `<input>`, at least
  160 px wide, in the page font, with a border and the background of an input. It is centred on the whole
  box, not on its label. Its style is in `src/core/preview/styles/diagramStyles.ts`.
- The diagram is an `<img>`: the page cannot hide one label inside it.
- `src/page/modules/diagramLayout.ts` lays a hidden copy of the drawing out to measure it. It removes the
  styles first, so colours cannot be read from that copy as it stands.

## What changes

### The tooltip

| Picked element | Tooltip |
| --- | --- |
| a double-click at the clicked point would open the field | **Comment**, **Edit**, and below them the small text "Double-click to edit" |
| any other element that can be commented (a group, an arrow without a label, a member row of a class, PlantUML and so on) | **Comment** alone, as today |

- The tooltip still shows on a click, and goes away in the same cases as today. Hovering is unchanged.
- **Edit** does exactly what the double-click does, through the same code: the tooltip goes, and the field
  opens on the element, focused, its text selected. On a `.mmd` diagram the file does not open.
- One function decides whether an element can be edited, for the double-click and for the button. The two
  can then never disagree.
- **Comment** keeps its look, its place in the tooltip and its shortcut. **Edit** has the secondary look of
  **Set target**. Its accessible name is "Edit the text of this element".
- **Set target**, when it is offered, overlaps neither button nor the hint. The tooltip stays inside the
  window, and does not cover the element when there is room above or below it.
- Where no tooltip shows today, none is added: an element with a thread opens its thread, and with comments
  hidden or turned off nothing shows. The double-click keeps working there as it does today.

### The field

| Aspect | While editing |
| --- | --- |
| Old label | not visible, no part of it, whatever the length of the typed text |
| Place | centred on the label itself, such as the name at the top of a class box, or the label of an arrow |
| Text | font family, size, weight, style, line height and colour of the drawn label, at the zoom shown; centred |
| Smallest size | 11 CSS pixels, when the diagram is shown so small that its labels are below that |
| Background | the fill of the shape; for an arrow, the background of its label; the page background when the fill is not one plain colour |
| Outline | one discreet line of 1 px at most, no shadow and no input background; the shape stays visible around it |
| Long text | the field widens with the text up to the width at which Mermaid wraps that label (the width of the element where Mermaid does not wrap), then wraps and grows in height, still centred |
| Limits | it stays inside the window; a text taller than the window scrolls inside the field |

- This holds in light and dark themes, and with the author's own colours (`style`, `classDef`).
- The field follows its element on scroll, zoom and a new render, and keeps the typed text, as today.
- The picture is not changed: the cover of the old label belongs to the overlay. A Markdown copy and an HTML
  export carry none of it.
- The wrapping is visual only. The field becomes a `<textarea>`, which must behave as the `<input>` did:
  Enter saves (with Shift too), no line break can be typed, pasted line breaks are dropped, the length
  limit stays, and a `<br/>` is shown and typed as written.
- A refusal still shows its reason beside the field, in its current style, without covering the typed text.

### Requirements

All the rows are SwRS in `proposed` state; no StRS changes, so no new approval is needed.

| Row | Change |
| --- | --- |
| `SwRS-MDOKFSTUDIO-EDIT-142`, description and normative behaviour | "When a reader double-clicks a box or a labelled arrow […] in reading mode, **or presses Edit on it once picked**, […]" |
| `EDIT-142` S1 | "a field of one line opens over the label" becomes "a field opens in the place of the label"; "and no button offers the edit" is removed |
| `EDIT-142` S10, new (nominal): **Edit** opens the same field | GIVEN a picked element, WHEN a double-click at the clicked point would open the field, THEN the tooltip shows **Edit** and "Double-click to edit", and **Edit** opens that field; otherwise it shows neither |
| `EDIT-142` S11, new (nominal): The field takes the place of the label | the table "The field" above, and the rule on line breaks |
| `EDIT-142`, verification notes | the field is centred on the label within 3 CSS pixels; contrast of at least 4.5:1 with the colours of the theme, and that of the drawn label with the author's colours; no keyboard way to pick an element |
| `SwRS-MDOKFSTUDIO-EDIT-143` S1, S6 | S1: **Edit** opens the field too, and the file does not open; S6: where no field opens, the tooltip has no **Edit** and no hint |
| `SwRS-MDOKFSTUDIO-REVIEW-091` S2 | beside **Comment**, **Edit** and its hint show as `EDIT-142` S10 says |

The code and tests carry the markers of these rows. Then run `just requirements-update`, and add a dated
entry to `requirements/tiers/log.md`.

### Documentation

- `docs/user/mermaid.md`, "Edit a text in the drawing": **Edit** is a second way in; the sentence "No button
  offers this edit" and the words "It has one line" go.
- `docs/user/review-comments.md`, "Pick an element and comment it": the tooltip also offers **Edit**.
- `CHANGELOG.md`, under `## Unreleased`: one `feat:` line.
- The writing skill and the CFM specification are unchanged: no rendered syntax changes.

## Decisions kept from the answers

| Decision | Where |
| --- | --- |
| An **Edit** button and the text "Double-click to edit", in English | "The tooltip" |
| A more natural edit mode, the visual choice left to us | "The field" |
| **Edit** and the hint only where the label can be edited today | "The tooltip" |
| **Edit** does exactly what the double-click does | "The tooltip" |
| Saving, cancelling, refusals and the written source do not change | "The field", C6 |
| Mermaid only, in the document and in a `.mmd` file; no new element type | "Out of scope" |
| Before and after screenshots, light and dark, in the pull request | C8 |
| Running batch batch-16 | "Goal" |

The user's **Edit** button replaces the decision of CR-753 to have no button.

## Out of scope

- Any element, diagram type or host that has no label edit today. This includes PlantUML, and `.mmd` files
  in the embedded Studio and the Copilot canvas.
- A tooltip on hover, an **Edit** button in the popover of a thread, a keyboard shortcut for **Edit**.
- Showing a `<br/>` as a real line break while typing.
- The protocol, `src/core/comments/diagramTextEdit.ts` and the host: no change is expected there.
- Filming the clip `edit-mermaid-text` again. Its GIF in the user guide will show the old field.

## Evidence

Page tests run in Chromium, in `test/page/diagramTextEditInChromium.test.ts` and
`test/page/diagramFileTextEditInChromium.test.ts`.

- **C1**: A click on a box and on a labelled arrow, in the document and in a `.mmd` file, shows **Comment**,
  **Edit** and the hint. Pressing **Edit** gives the same field, value, focus and selection as the
  double-click, and the `.mmd` file does not open.
- **C2**: A click on a group, an unlabelled arrow, a class member row and a PlantUML box shows **Comment**
  alone. So does a `.mmd` element in the web Studio and the Copilot canvas. An element with a thread,
  comments hidden and comments off show no tooltip, and the double-click still opens the field.
- **C3**: **Comment**, **Edit**, the hint and **Set target** do not overlap and stay inside the window, also
  for an element at each edge of it.
- **C4**: For a flowchart box, a diamond, a class name, a participant and an arrow label: the computed font
  and colour of the field are those of the drawn label, and its centre is within 3 CSS pixels of the
  label's. With the field emptied, a screenshot of the label's area shows no pixel of the old text. Run in
  a light and a dark theme, and once with a `classDef` that sets a fill and a text colour.
- **C5**: A text of several times the label's length wraps, is wholly visible and makes the field taller. A
  short one stays on one line. The field stays on its element after a scroll and a zoom.
- **C6**: Enter, Shift+Enter, Escape, a press outside, an input method composition, an empty text and a paste
  with line breaks give the outcomes of today, and the written source is the same. The existing tests of
  `EDIT-142` and `EDIT-143` pass. Only their selector of the field, and the check that the pick has no edit
  button, may change.
- **C7**: In real VS Code, `test/integration/realInput/diagramTextEdit.ts` edits one label through **Edit**.
  The heavy CI jobs run on the branch.
- **C8**: Visual scenarios show the tooltip and the open field with a long text, light and dark
  (`test/visual/diagramPickScenarios.ts`). The pull request body shows the same diamond before and after, in
  the tooltip and in edit mode, light and dark, with a neutral sample text.
- **C9**: `just requirements-lint` passes, and `just check` passes on the rebased head.

## Questions

None that needs the user.
