C = "src/page/features/editorChrome.ts"
L = "page/runtimeEditPaletteLines.test.js"
P = "page/runtimeEditPalette.test.js"
BREAKS = [
  ("no palette line under the band", C, 'host.setAttribute("data-sphinx-palette-top", "true");', '', [L]),
  ("line ignores the band", C, 'Math.ceil(reading) + "px"', '"0px"', [L]),
  ("line ignores the toolbar", C, 'const clear = tall && toolbarUsableTop(bar, edit.palette!.element) <= readingAreaTop() + 0.5;', 'const clear = tall;', [L]),
  ("line measured on every scroll", C, 'if (key === (edit.paletteTopKey ?? "")) return;', '', [L]),
  ("no scroll padding", C, 'if (padding) document.documentElement?.style?.setProperty?.("scroll-padding-top", padding);', 'if (padding) void padding;', [L]),
  ("padding kept above the frame", C, 'const padding = !(small && stuck)', 'const padding = !small', [L]),
  ("tall frame padding as a small one", C, 'Math.ceil(tallTop + bar.height + 8)', 'Math.ceil(tallTop + bar.height)', [L]),
  ("room from the frame", C, 'const top = hostTop !== undefined && Number.isFinite(hostTop) ? hostTop : frame?.top;', 'const top = frame?.top;', [L]),
  ("static not rechecked on scroll", C, '''window.addEventListener("scroll", () => {
        if (state.activeBlockEdit?.host) syncPaletteSticky(state.activeBlockEdit);''', '''window.addEventListener("scroll", () => {
        ''', [P]),
  ("no aria label", "src/page/modules/editPalette.ts", '"Edition palette"', '"Palette"', [P]),
  ("admonition keeps its overflow", "src/core/preview/styles/admonitionEditStyles.ts", "overflow: visible;", "overflow: auto;", ["core/preview/previewStylesGutter.test.js"]),
  ("palette after the frame", C, 'edit.host.insertBefore(paletteElement, edit.element);', 'edit.host.appendChild(paletteElement);', [L]),
]
