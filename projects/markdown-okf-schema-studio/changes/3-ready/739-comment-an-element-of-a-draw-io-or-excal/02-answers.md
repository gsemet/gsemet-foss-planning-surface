Short name: `drawing-elements`

# Answers

The user marked this item for the running batch on the board (2026-12-28): their go. Relayed by the
Chief of Staff with the rule of the sister subject: a Fable advisor decides open points; only a question
that changes what the owner gets goes to them. The sister changes are CR-731 to CR-734
(`../../4-batch/1-pending/73[1-4]-*/`): their decisions carry over.

## Decided by the Fable advisor (2026-12-28)

1. drawing-elements-A1, forms: every drawn form offers elements: fence, directive with a body, `{drawio}` / `{excalidraw}` / `{figure}` / `{image}` with a path, an image link alone on its line. Exported `.drawio.svg` / `.png` and `.excalidraw.svg` / `.png` offer none. In draw.io only the drawn page counts (`:page:`, else the first). The file is never written.
2. drawing-elements-A2, elements (stored words `box`, `arrow`, `subgraph`):
   - draw.io box: a vertex without child vertices, free text and image shapes included. Arrow: any edge, connected or not; its label picks it. Group: a vertex with child vertices; children win.
   - Excalidraw box: rectangle, diamond, ellipse, free text, image; bound text picks its container. Arrow: `arrow`, bound or not. Group: `frame` / `magicframe`.
   - Never: layers, cells `0` / `1`, hidden cells, page background; Excalidraw `groupIds` groups (the click picks the member), `line`, `freedraw`, embeddables, deleted elements.
   - More than 500 arrows: no element is offered.
3. drawing-elements-A3, stored target: no new attribute. `id` is the cell or element id, always stored, arrows included. `from` / `to` are the connected ids; an unbound end takes the outside sign of CR-733. The text is the label as the source writes it (draw.io `value`; Excalidraw `text` of the element or its bound text), else the id; `start` / `end` are that run in the fence or file text. Finding again: the shipped rule of REVIEW-088.
4. drawing-elements-A4: a compressed draw.io page offers no element (whole-diagram comment), as content not written in the visible source (diagram-elements-Q7).
5. drawing-elements-A5: no page is stored; the search runs in the page that the diagram of that rank draws; if `:page:` changes, "Target not found".
6. drawing-elements-A6, proof first (as diagram-elements-Q15): the coder proves in Chromium that the drawn picture gives each element's area before coding the rest, and reports.
7. drawing-elements-A7: CFM 0.2 (unpublished) is extended, no new version.
8. drawing-elements-A8: two stacked changes by format, document and file forms in each: **Excalidraw first** (this item, lower risk), then draw.io (`comment-an-element-of-a-draw-io-diagram`), both on top of CR-734. If the draw.io area proof fails, draw.io may slip past 1.19.0 and Excalidraw ships.
9. drawing-elements-A9, approved text of `StRS-MDOKFSTUDIO-REVIEW-002` (**draft until the owner approves it**):
   - sentence, after the draw.io change: "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or of a draw.io or Excalidraw drawing, comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
   - S1 step 1: "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or of a draw.io or Excalidraw drawing, and a Comment button appears beside it"
   - the Excalidraw change alone writes "or of an Excalidraw drawing".

Destination: running batch batch-16.
Spec critic: yes (what the user sees, a stored format).
## Specification questions and spec critics, decided by the Fable advisor (2026-12-28; both formats)

- drawing-elements-D1: an arrow end connected to nothing is stored as `?`, at both ends.
- drawing-elements-D2: an arrow with a `?` end whose id is gone is looked for by its label only, else "Target not found" (accepted departure from A3).
- drawing-elements-D3: an arrow in reach wins over a box that contains its whole line (Excalidraw and draw.io only).
- drawing-elements-D4: an Excalidraw frame's `name`, when written, is its stored text, else the id; a click on the drawn name picks the frame.
- drawing-elements-D5: the comment box quotes the label alone, line breaks as spaces; an arrow quotes its two end labels and its own; the id only where there is no label; draw.io tags and escapes are undone for the quote, the stored text stays as A3.
- drawing-elements-D6: a draw.io `edgeLabel` child picks its arrow, never a box; an arrow without `value` quotes the child label's text.
- drawing-elements-D7: a changed `:page:` may find a cell with the same id or label in the new page; accepted and documented.
- drawing-elements-E1: the approved texts say "frame" for Excalidraw, never "group".
- drawing-elements-E2: label, id or end id over 10 000 UTF-16 code units: the element offers nothing; a blank label gives the id.
- drawing-elements-G1: a draw.io group that draws nothing of its own is never an element; a click inside picks the member under the pointer.
- drawing-elements-G2: the cell with the stored id stays the element whatever its stored word now (stated departure in REVIEW-088, with its check).
- drawing-elements-G3: a click on a box label drawn outside its shape picks the box.

Final approved texts of `StRS-MDOKFSTUDIO-REVIEW-002`, replacing A9 (**draft until the owner approves**):

- both formats, sentence: "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, a shape, an arrow or a frame of an Excalidraw drawing, or a shape, an arrow or a group of a draw.io drawing comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
- both formats, S1 step 1: "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, a shape, an arrow or a frame of an Excalidraw drawing, or a shape, an arrow or a group of a draw.io drawing, and a Comment button appears beside it"
- Excalidraw change alone, sentence: "... picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or a shape, an arrow or a frame of an Excalidraw drawing, comments on that element, ..."
- Excalidraw change alone, S1 step 1: "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, or a shape, an arrow or a frame of an Excalidraw drawing, and a Comment button appears beside it"

Critic fixes to apply, no question (each change takes those that concern it):
- Excalidraw: write "a shape whose width and height are both 0, and an arrow, line or freedraw with fewer than two points", with that arrow in C7; `comments.ts` is 759 lines at `adea5c41` (or drop the counts).
- draw.io: an arrow whose end has no visible state, or a free end without a terminal point, is not drawn (Core, C3, C4; replace "(a hidden one)" by a drawn example); count toward 500 only the arrows that are elements (C6); add to C3 an id shared by two cells and a group whose children are all hidden; a bare `<mxGraphModel>` is its one page whatever `:page:` asks (C9); name the document type case in "Still not offered", C13 and `docs/user/drawio.md`.

Spec critic: ran on 2026-12-28; none again.

## Owner approval of StRS-MDOKFSTUDIO-REVIEW-002 (2026-12-28)

Asked by the Chief of Staff with both authored texts in front of the owner (the draw.io wording of CR-740, which covers Excalidraw). Owner's answer: "J'approuve". The texts are approved as written in the CR-740 specification. If draw.io is dropped, its mention is removed from them and the Excalidraw wording of CR-739 applies.

## Target release (2026-12-31)

The user's answer "Oui pour reporter", relayed by the Surface Chief of Staff: this change leaves 1.19.0 and goes to 1.20.0. Postponed, not cancelled.
