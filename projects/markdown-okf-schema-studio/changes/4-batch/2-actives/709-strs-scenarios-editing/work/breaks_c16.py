I = "src/page/modules/inlineEditActions.ts"
E = "src/page/modules/editActions.ts"
H = "src/session/features/hostRequests.ts"
D = "src/core/mapping/mystTargets.ts"
P = "src/core/protocol/pageToHost.ts"
Q = "src/page/modules/editPalettePopovers.ts"
BREAKS = [
    ("101S3 length", I, "value.length <= 200 &&", "value.length <= 2000 &&", ["page/modules/editActions.test"]),
    ("101S3 backtick selection", I, "if (/[`<>\\r\\n]/u.test(selected)) return undefined;", "if (/[<>\\r\\n]/u.test(selected)) return undefined;", ["page/modules/editActions.test"]),
    ("103S2 comma", E, "/[\\s,]/u.test(ctx.arg)", "/\\s/u.test(ctx.arg)", ["page/modules/editActions.test"]),
    ("103S3 role argument", E, "!roleArgument(ctx.arg) || /[\\s,]/u", "!ctx.arg || /[\\s,]/u", ["page/modules/editActions.test"]),
    ("102S4 error text", H, "reason: error instanceof Error ? error.message : String(error) });\n    });\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-109", "reason: (error as Error).message });\n    });\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-109", ["session/paletteReq.requirements.test"]),
    ("102S4 name characters", D, "/[`<>\\r\\n]/u.test(withoutExtension)", "/[`]/u.test(withoutExtension)", ["core/mapping/mystTargets.test", "session/paletteReq.requirements.test"]),
    ("102S4 envelope", P, "isBoundedString(message.editId, MAX_EDIT_ID_LENGTH) && message.editId !== \"\";", "isBoundedString(message.editId, MAX_EDIT_ID_LENGTH);", ["core/protocol/pageToHost.test"]),
    ("100S3 first", Q, "const first = visible()[0];\n      if (first) choose(first.value);", "const first = visible()[visible().length - 1];\n      if (first) choose(first.value);", ["page/modules/editPalette.test"]),
    ("100S3 meta", Q, "if (event.metaKey || event.ctrlKey) {\n        closePopover();\n        deps.onDone?.();\n        return;\n      }\n      const first = visible()[0];", "if (event.ctrlKey) {\n        closePopover();\n        deps.onDone?.();\n        return;\n      }\n      const first = visible()[0];", ["page/modules/editPalette.test"]),
    ("100S3 up", Q, "if (next < 0) field.focus({ preventScroll: true });", "if (next < -1) field.focus({ preventScroll: true });", ["page/modules/editPalette.test"]),
]
