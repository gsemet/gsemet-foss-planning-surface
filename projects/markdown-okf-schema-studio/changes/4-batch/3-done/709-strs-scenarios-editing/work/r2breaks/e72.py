BREAKS=[
 ("group start never set", "src/page/modules/editPalette.ts", 'button.setAttribute("data-edit-group-start", "true");', 'void 0;', ["page/modules/editPalette.test.ts"]),
 ("mode attr stale", "src/page/modules/editPalette.ts", 'root.setAttribute("data-palette-mode", mode);', 'root.setAttribute("data-palette-mode", "gfm");', ["page/modules/editPalette.test.ts", "page/modules/paletteReq.requirements.test.ts"]),
]
BREAKS += [
 ("same mode rebuilds", "src/page/modules/editPalette.ts", "if (chosen === mode) return;", "if (false) return;", ["page/modules/paletteReq.requirements.test.ts"]),
]
BREAKS += [
 ("full not stored", "src/session/workspaceChoices.ts", "this.storage?.update(PALETTE_MODE_STORAGE_KEY, choices.paletteMode),", "this.storage?.update(PALETTE_MODE_STORAGE_KEY, choices.paletteMode === \"full\" ? \"gfm\" : choices.paletteMode),", ["session/diagReq.viewState.requirements.test.ts"]),
]
