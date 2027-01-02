BREAKS = [
    ("003#S1 cell select all / delete line", "src/page/features/tableCellEditor.ts", "if (textControls.hostEditKey(event)) return;", 'if (event.key?.toLowerCase() !== "a" && textControls.hostEditKey(event)) return;', ["page/runtimeBlockEditor.test.ts"]),
    ("003#S2 focus wiring", "src/session/sessionFactory.ts", "        manager.syncEditingContext();\n", "\n", ["session/eventFanOut.test.ts"]),
    ("003#S2 Cmd+K taken", "src/page/modules/editCommandKey.ts", 'if (key === "k" && event.shiftKey)', 'if (key === "k" && (event.shiftKey || mac))', ["page/modules/editCommandKey.test.ts"]),
    ("003#S2 field undo kept", "src/page/features/frontmatterValueEditor.ts", "    if (rt.textControls.keepUndoInControl(event)) return;\n", "\n", ["page/fmtableReqFrontmatter.requirements.test.ts"]),
    ("003#S1 page runs its own key", "src/page/features/textControls.ts", "    event.preventDefault?.();\n    return true;\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-003\n  // Applies", "    return true;\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-003\n  // Applies", ["page/blockEditorInChromium.test.ts"]),
]
