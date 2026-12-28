P = "src/page/modules/editPalette.ts"
B = "src/page/features/blockSourceEditor.ts"
T = ["page/runtimeEditPalette.test"]
BREAKS = [
    ("076S1", P, """      if (scope !== "block") return;
      closePopover();""", """      if (scope !== "block") return;""", T),
    ("076S3", B, "(isApplePlatform() ? event.metaKey && !event.ctrlKey : event.ctrlKey && !event.metaKey)", "(event.metaKey || event.ctrlKey)", T),
    ("076S4", P, """      event.stopPropagation?.();
      listOpen = false;
      backToText();
    } else""", """      event.stopPropagation?.();
      listOpen = false;
      setMode("strict");
      backToText();
    } else""", T),
    ("076S5", P, """    if (event.isComposing) return;
    if (event.key === "Escape") {
      // First""", """    if (event.key === "Escape") {
      // First""", T),
    ("072S5", P, """    setMode(chosen as EditActionMode);
    deps.onModeChange""", """    mode = chosen as EditActionMode;
    deps.onModeChange""", T),
    ("072S4", B, """      mode: state.paletteMode,
      modeShortcut""", """      mode: edit.insertAfterLine !== undefined ? "strict" : state.paletteMode,
      modeShortcut""", T),
    ("072S8", "src/page/features/tableCellEditor.ts", "        mode: state.paletteMode,", "        mode: \"myst\",", ["page/runtimePaletteActions.test"]),
]
