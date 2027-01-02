BREAKS=[
 ("reading-click-edits", "src/page/features/linkEditing.ts", 'if (!editMode || event.type === "auxclick") return false;', 'if (event.type === "auxclick") return false;', ["page/linkEditModeClick.test.ts"]),
 ("edit-overlay-catches", "src/core/preview/styles/editModeStyles.ts", """.myst-grid-card-link::after {
  pointer-events: none;""", """.myst-grid-card-link::after {
  pointer-events: auto;""", ["core/preview/gridCardEditStyles.test.ts"]),
 ("title-line-1", "src/core/render/mystGridToctree.ts", 'addPart("title", inner, lineProperties(node.position?.start?.line));', 'addPart("title", inner, lineProperties(1));', ["session/boxBlockSourceLines.test.ts"]),
]
