P = "src/page/modules/editPalette.ts"
L = "src/page/modules/linkPanel.ts"
T = ["page/runtimeEditPalette.test"]
BREAKS = [
    ("079S5", L, "      if (closed) return;\n      const next", "      const next", T),
    ("078S2", P, '    openButton?.setAttribute("aria-expanded", "false");', '', T),
    ("078S4", P, "      if (event.isComposing || !openMenu) return false;", "      if (event.isComposing || !openMenu || openMenu.getAttribute(\"data-edit-popover\") !== \"heading\") return false;", T),
]
