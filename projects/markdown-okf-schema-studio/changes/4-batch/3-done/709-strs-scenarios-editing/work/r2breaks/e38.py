N=["page/runtimeStructuralNavigation.test.ts"]
BREAKS=[
 ("cell-ring-colour", "src/core/preview/styles/editModeStyles.ts", """[data-sphinx-preview-cell-focus="true"] {
  outline: 2px solid var(--studio-focusBorder, Highlight);""", """[data-sphinx-preview-cell-focus="true"] {
  outline: 2px solid red;""", ["core/preview/previewStyles.test.ts"]),
 ("include-entered", "src/page/features/structuralNavigationView.ts", "describe(tree, block, rt.blocks.isIncludedBlock(block))", "describe(tree, block, false)", N),
 ("tab-panel-unseen", "src/page/features/structuralNavigationView.ts", "children ??= table() ? [] :", "children ??= table() || element.getAttribute(\"class\") === \"myst-tab-set\" ? [] :", N),
 ("modifiers-walk", "src/page/features/blockSelectionView.ts", "|| !plainKeyTarget(event)) return;\n        if (!structural", ") return;\n        if (!structural", N),
]
