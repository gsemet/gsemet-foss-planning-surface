BREAKS = [
    ("S1 every handle built at once", "src/page/features/handleZone.ts", "const near = nearBlocks();", "const near = nearBlocks.length === 0 ? undefined : nearBlocks();",
     ["page/editHandlesNearViewportInChromium.test.js"]),
    ("S1 nothing comes into the zone", "src/page/features/handleZone.ts", "rt.scroll.onZoneChange?.(() => build());", "",
     ["page/editHandlesNearViewportInChromium.test.js"]),
    ("S2 first Tab builds nothing", "src/page/features/handleZone.ts", "    buildEverything();\n  }, true);", "  }, true);",
     ["page/editHandlesNearViewportInChromium.test.js"]),
    ("S2 Tab in the editor builds", "src/page/features/handleZone.ts",
     "if (target instanceof Element && target.closest(\"[data-sphinx-preview-block-editor]\")) return;", "void target;",
     ["page/editHandlesNearViewportInChromium.test.js"]),
]
