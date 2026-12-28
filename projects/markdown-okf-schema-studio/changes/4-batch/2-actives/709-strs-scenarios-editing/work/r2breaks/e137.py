BREAKS = [
    ("S1 opening keeps the button", "src/page/features/blockEditor.ts", "rt.editMode.setEditHover(undefined);", "",
     ["page/runtimePaletteActions.test.js"]),
    ("S1 hover of the edited figure shows it", "src/page/features/editMode.ts",
     "return element.getAttribute(\"data-sphinx-preview-editing\") === \"true\" ? undefined : element;", "return element;",
     ["page/runtimePaletteActions.test.js"]),
    ("S2 a scroll hides", "src/page/modules/figurePanel.ts", "if (current) place(current);", "hide();",
     ["page/figureEditButtonClearance.test.js"]),
    ("S2 the button in the content", "src/page/modules/figurePanel.ts", "document.body.appendChild(created);",
     "(document.querySelector(\"figure\") as HTMLElement | null ?? document.body).appendChild(created);",
     ["page/runtimePaletteActions.test.js"]),
]
