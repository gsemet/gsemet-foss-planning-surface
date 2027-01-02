# QA result: area 2, mouse and navigation

Head `76eab682b` of `main`, real VS Code on Windows 11, isolated profile, extension loaded from a
detached worktree, mouse drags and wheel sent as real input through the debug port. Command output:
[evidence/output.md](evidence/output.md); inputs: `evidence/fixtures/`; scripts:
`evidence/scripts/` (`launch.mjs`, then `q.mjs <worktree> <step>`).

No data loss, no crash, no unusable feature. The three findings below are for the owner: fix the
code or the doc, now or as a CR.

## Findings

- **Zoom does not resize Mermaid, PlantUML or images.** Steps: open a document with a Mermaid
  fence, a PlantUML fence, a Vega-Lite chart and an SVG image, press Zoom in up to 200 %. Expected
  (a reader zooms to read; the chart guide says charts follow the zoom): diagram labels grow with
  the text. Actual: body text goes from 14 to 28 px and the chart grows, while Mermaid stays
  241x37 px, PlantUML 104x119 px and the image 200x60 px, also at 70 %. No requirement or guide
  page says either way for diagrams. [Screenshot](evidence/zoom-diagrams-200.png).
- **Back to a file deleted meanwhile shows no warning when its tab is still open.** Steps: open
  `gone.md` in Studio (`*.md` associated with Studio), follow a link to `pnav.md`, delete
  `gone.md`, press Back. Expected (`SwRS-MDOKFSTUDIO-PREVIEW-051`, S6): the warning "could not go
  back", the history unchanged. Actual: no warning; the `gone.md` tab comes to the front with
  "Preview source missing", a page with no toolbar, so no Next to return with; the reader clicks
  the other tab. With the `gone.md` tab closed first, the warning shows as required.
  [Screenshot](evidence/back-deleted-keep.png).
- **Split pair with Anchor off: a link clicked in Studio changes the other pane.** Steps: Studio
  tab, **Split Editor Right**, turn Anchor off, click a link to another Markdown file in the Studio
  pane. Expected ([open-studio.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/main/docs/user/open-studio.md):
  "Turn the Anchor off and each pane keeps its own document"): the source pane keeps its
  document. Actual: the target opens as text in the source pane, replacing what it showed, and the
  Studio pane stays on the old page. Without any pair, a Studio tab in the right group also opens a
  link's target in the left group, so this is where links open in general.
  [Screenshot](evidence/pair-anchor-off-link.png).

## Area 2 lines of the earlier report, each one

- **Drag of rows by mouse, table row move: tested, no defect.** Pipe table, list-table, table in an
  alert; drops on the header, outside and in another table refused; drop line shown; one undo
  restores; a row moved with its cell editor open keeps the typed text.
- **Drag of columns: tested, no defect.** Pipe table, list-table with `:widths:`, table in an
  alert.
- **Drag of list items: tested, no defect.** Item with a sub-list and a code block, ordered list
  numbering, task items in an alert, drop on another list or level refused, one undo.
- **Drag of properties: tested, no defect** for the items of a list property. Properties
  themselves have no drag handle, and neither the docs nor the requirements offer one.
- **Scroll synchronisation: tested, no defect.** Both directions, side preview and split pair, to
  the top and bottom; `scrollPreviewWithEditor` off and `scrollEditorWithPreview` off; position kept
  while typing in the source.
- **Anchor: tested**, one finding above (links with Anchor off). On, off, on again, both layouts;
  the pair follows links, Back and Next while on.
- **Back and Next after links: tested**, one finding above (deleted file). Side preview and Studio
  tabs, in-page anchors and other files; text typed in an open block editor or properties editor
  is kept.
- **Zoom effect: tested**, one finding above (diagrams). 70 to 200 % limits and tooltips, reading
  line kept, zoom remembered, table and list handles follow and drag at 70 % and 200 %.

Every line was testable on this machine. Not tried: macOS and Linux (this machine is Windows).
The clipboard was not used, so it was left as it was.
