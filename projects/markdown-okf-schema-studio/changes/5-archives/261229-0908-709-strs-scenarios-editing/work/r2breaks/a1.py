B = []
B.append(("020#S1 up label", "src/page/features/blockMoves.ts", 'owns ? "Move the selected blocks " + direction : spec.label;', 'owns && direction === "down" ? "Move the selected blocks " + direction : spec.label;', ["page/runtimeBlockSelection.test.ts"]))
B.append(("078#S4 plain emoji click", "src/page/modules/editPalettePopovers.ts", "choose(entry.char, event.shiftKey === true);\n      });", "choose(entry.char, true);\n      });", ["page/modules/editPalette.test.ts"]))
B.append(("129#S6 cell roleKbd", "src/core/palette/paletteActions.ts", 'modes: ["myst"],\n    scopes: ["block", "cell"],\n  },\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-127', 'modes: ["myst"],\n    scopes: ["block"],\n  },\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-127', ["page/runtimePaletteActions.test.ts"]))
B.append(("105#S9 width focus", "src/page/modules/figurePanel.ts", "firstProblem.focus({ preventScroll: true });", 'source.focus({ preventScroll: true });', ["page/runtimePaletteActions.test.ts"]))
B.append(("118#S8 meta chord", "src/page/modules/editActions.ts", 'if (shortcut.modifier === "any" ? false : !primary) continue;', 'if (event.metaKey && shortcut.modifier === "any") continue;\n      if (shortcut.modifier === "any" ? false : !primary) continue;', ["page/runtimeEditorFlush.test.ts"]))
B.append(("132#S1 S2 750 ms", "src/session/features/scrollSync.ts", "OWN_EDIT_ECHO_MS = 750;", "OWN_EDIT_ECHO_MS = 500;", ["session/blockReq.requirements.test.ts"]))
BREAKS = B
