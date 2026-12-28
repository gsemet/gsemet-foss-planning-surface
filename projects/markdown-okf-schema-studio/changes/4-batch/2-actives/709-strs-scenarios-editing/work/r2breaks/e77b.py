C = "src/page/features/editorChrome.ts"
L = "page/runtimeEditPaletteLines.test.js"
P = "page/runtimeEditPalette.test.js"
BREAKS = [
  ("no scroll padding", C, 'if (padding) document.documentElement?.style?.setProperty?.("scroll-padding-top", padding);', 'if (padding) void padding;', [L]),
  ("tall frame padding as a small one", C, 'Math.ceil(tallTop + bar.height + 8)', 'Math.ceil(tallTop + bar.height)', [L]),
]
