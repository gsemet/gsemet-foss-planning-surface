Q = "src/page/modules/editPalettePopovers.ts"
BREAKS = [
    ("100S3 up", Q, "const next = at + (event.key === \"ArrowDown\" ? 1 : -1);\n          if (next < 0) field.focus({ preventScroll: true });\n          else shown", "const next = at + (event.key === \"ArrowDown\" ? 1 : -1);\n          if (next < -1) field.focus({ preventScroll: true });\n          else shown", ["page/modules/editPalette.test"]),
]
