BREAKS=[
 ("container-opens-item", "src/page/features/mappedBlocks.ts", "if (sourceRange) return { element: admonition, sourceRange };", "if (sourceRange) return { element: admonition.querySelector(\"li\") as HTMLElement, sourceRange };", ["session/listItemEditOpen.test.ts"]),
 ("item-opens-list", "src/page/features/mappedBlocks.ts", "if (item && item.parentElement === list) {", "if (item && item.parentElement === list && options.exact) {", ["session/listItemEditOpen.test.ts"]),
]
