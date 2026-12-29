N=["page/runtimeEditorScenarios.test.ts"]
F="src/page/features/textControls.ts"
BREAKS=[
 ("no-select", F, "[\"INPUT\", \"TEXTAREA\", \"SELECT\"].includes(String(active.tagName", "[\"INPUT\", \"TEXTAREA\"].includes(String(active.tagName", N),
 ("no-editable", F, "|| (active as HTMLElement).isContentEditable === true;", ";", N),
 ("frame-counts", F, "|| edit.element.contains?.(active)) return false;", ") return false;", N),
 ("table-always-focus", "src/page/features/tableCellEditor.ts", "if (textControls.focusMovedToAnotherField(edit)) {", "if (false) {", N),
]
