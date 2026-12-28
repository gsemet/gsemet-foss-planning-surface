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
