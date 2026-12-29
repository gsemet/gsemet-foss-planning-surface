U = ["page/modules/editPalette.test.js"]
A = ["page/modules/editActions.test.js"]
R = ["page/runtimeEditPalette.test.js"]
P = "src/page/modules/editPalette.ts"
B = "src/page/modules/blockEditActions.ts"
BREAKS = [
    ("093-s1-none-lit", P, '    button.setAttribute("aria-expanded", "true");\n    openMenu = menu;',
     '    button.setAttribute("aria-expanded", "true");\n    if (action.popoverAtCaret) (menu.children[0] as unknown as HTMLElement | undefined)?.setAttribute("data-active", "true");\n    openMenu = menu;', U),
    ("093-s3-info", B, "if (ctx.arg !== undefined && !ALERT_TYPES.includes(ctx.arg)) return undefined;",
     'if (ctx.arg !== undefined && ctx.arg !== "INFO" && !ALERT_TYPES.includes(ctx.arg)) return undefined;', A),
    ("093-s3-same-type", B, "ctx.arg === undefined || ctx.arg === existing.type ? undefined",
     'ctx.arg === undefined || (ctx.arg === existing.type && ctx.arg === "NOTE") ? undefined', A + U),
    ("093-s5-modifiers", P, "choices.length > 0 && !event.altKey && !event.metaKey && !event.ctrlKey) {",
     "choices.length > 0) {", U),
    ("093-s5-shift-enter", P, 'if (event.key === "Enter" && !event.shiftKey && caretIndex >= 0) {',
     'if (event.key === "Enter" && caretIndex >= 0) {', U),
    ("093-s5-page-keys", P, '["ArrowLeft", "ArrowRight", "Home", "End", "PageUp", "PageDown"]',
     '["ArrowLeft"]', U),
    ("093-s5-typing", "src/page/features/blockSourceEditor.ts",
     "      palette.closePopover();\n      edit.closeLinkPanel?.(false);\n      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n      palette.updateAvailability();\n      revealCaret();",
     "      edit.closeLinkPanel?.(false);\n      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n      palette.updateAvailability();\n      revealCaret();", R),
    ("093-s5-escape", P, '        event.stopPropagation?.();\n        const atCaret = caretAction !== undefined;\n        closePopover();',
     '        event.stopPropagation?.();\n        const atCaret = caretAction !== undefined;\n        if (!atCaret) closePopover();', R),
]
