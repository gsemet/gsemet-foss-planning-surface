N=["core/preview/gridCardEditStyles.test.ts"]
F="src/core/preview/styles/gridCardEditStyles.ts"
BREAKS=[
 ("card-rule-leaks", F, "#sphinx-myst-preview-content .myst-grid-card .sphinx-preview-block-editor {", "#sphinx-myst-preview-content .sphinx-preview-block-editor {", N),
 ("auto-reads-min", "src/core/render/mystGridToctree.ts", "? \"repeat(auto-fit, minmax(14em, 1fr))\"", "? \"repeat(auto-fit, minmax(var(--myst-grid-track-min, 14em), 1fr))\"", N),
]
