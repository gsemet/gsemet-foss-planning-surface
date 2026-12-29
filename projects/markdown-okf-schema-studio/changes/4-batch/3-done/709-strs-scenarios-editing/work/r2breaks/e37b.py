F="src/page/features/insertPoints.ts"
T=["page/runtimeEmptyDocumentStart.test.ts"]
BREAKS=[
 ("targets", F, "[\"INPUT\", \"TEXTAREA\", \"SELECT\", \"BUTTON\", \"A\"]", "[\"INPUT\", \"TEXTAREA\"]", T),
 ("field-open", F, "editInFlight(state) || state.activeFrontmatterEdit) return;", "editInFlight(state)) return;", T),
 ("toggle-owns", F, "(target === rt.editModeButton || start.contains(target))", "start.contains(target)", T),
 ("shown-when-failed", F, "      if (!rt.blocks.hasRenderedPreview()) {", "      if (false) {", T),
]
