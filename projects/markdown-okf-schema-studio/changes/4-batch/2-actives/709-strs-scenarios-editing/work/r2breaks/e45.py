F="src/page/features/listItemMove.ts"; T=["page/runtimeListItemMove.test.ts"]
BREAKS=[
 ("always-after", F, "return { index: found, before: y < rectangle.top + rectangle.height / 2 };", "return { index: found, before: false };", T),
 ("in-place-moves", F, "if (index === from || (index === from - 1 && !before) || (index === from + 1 && before)) return;", "if (index === from || (index === from + 1 && before)) return;", T),
 ("outside-keeps-line", F, "if (!target) {\n      clearDropIndicator();\n      return;", "if (!target) {\n      return;", T),
 ("dragend-keeps", F, "  function finishDrag(): void {\n    dragged?.item.removeAttribute(\"data-okf-list-item-dragging\");\n    dragged = undefined;\n    clearDropIndicator();", "  function finishDrag(): void {\n    dragged = undefined;", T),
 ("nested-changes-level", F, "const boxes = itemsOf(dragged.list).map((item) => item.getBoundingClientRect());", "const boxes = itemsOf(dragged.list).map((item) => item.getBoundingClientRect()); if (dragged.list.parentElement?.tagName === \"LI\") return { index: 0, before: false };", T),
 ("drag-while-pending", F, "if (busy() || index < 0) {", "if (!state.editMode || index < 0) {", T),
]
