BREAKS=[
 ("pin-no-shift", "src/page/features/scrollCore.ts", "edit.host ?? edit.element, edit.paletteShift ?? 0)", "edit.host ?? edit.element, 0)", ["page/runtimeEditPinScenarios.test.ts"]),
 ("close-no-clamp", "src/page/features/blockEditor.ts", "Math.max(0, Math.min(rt.scroll.maxScrollTop(), window.scrollY - edit.paletteShift))", "window.scrollY - edit.paletteShift", ["page/blockReq.requirements.test.ts"]),
 ("close-no-anchor", "src/page/features/blockEditor.ts", "state.anchor = { line: restoredLine, owner: state.anchor?.owner ?? \"preview\" };", "void restoredLine;", ["page/blockReq.requirements.test.ts"]),
]
