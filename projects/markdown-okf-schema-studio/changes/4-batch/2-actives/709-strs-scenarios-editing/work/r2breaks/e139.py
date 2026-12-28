T = ["page/editHandlesNearViewportInChromium.test.js"]
BREAKS = [
    ("139#S1 every handle built at once", "src/page/features/handleZone.ts", "const near = nearBlocks();",
     "const near = nearBlocks.length === 0 ? undefined : nearBlocks();", T),
    ("139#S2 an open marks every paragraph", "src/page/features/editMode.ts", "    rt.selection.rememberSelectionAnchor(target);\n",
     "    rt.selection.rememberSelectionAnchor(target);\n    document.querySelectorAll(\"p\").forEach((p) => p.setAttribute(\"data-x\", \"1\"));\n", T),
    ("139#S2 an open reads every mapped block", "src/page/features/editMode.ts", "    rt.selection.rememberSelectionAnchor(target);\n",
     "    rt.selection.rememberSelectionAnchor(target);\n    document.querySelectorAll(\"p\").forEach((p) => p.getAttribute(\"data-sphinx-source-file\"));\n", T),
]
