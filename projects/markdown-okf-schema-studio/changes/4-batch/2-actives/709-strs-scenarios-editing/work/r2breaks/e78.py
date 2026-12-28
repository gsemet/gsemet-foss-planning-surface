P="src/page/modules/editPalette.ts"
T=["page/runtimePalettePopovers.test.ts","page/runtimeEditPalette.test.ts","page/modules/editPalette.test.ts"]
BREAKS=[
 ("78 typing/mousedown keep popover", "src/page/features/blockSourceEditor.ts", ["textarea.addEventListener(\"mousedown\", () => {\n      palette.closePopover();","      palette.closePopover();\n      edit.closeLinkPanel?.(false);"], ["textarea.addEventListener(\"mousedown\", () => {\n","      edit.closeLinkPanel?.(false);"], T),
 ("78 no haspopup", P, "button.setAttribute(\"aria-haspopup\", \"menu\");", "", T),
 ("78 expanded stays", P, "openButton?.setAttribute(\"aria-expanded\", \"false\");", "", T),
 ("78 no refocus", P, "if (hadFocus && refocus) deps.getControl().focus({ preventScroll: true });", "", T),
 ("78 closing not guarded", P, "if (closing) return;", "", T),
 ("78 not pulled back", P, "const at = Number.isFinite(room) && room > 0 ? Math.min(left, room) : left;", "const at = left;", T),
 ("79 popover blur no save", P, "if (next && deps.isInsideFrame?.(next)) return;\n    deps.onLeave?.();\n  }\n\n  function trackFocus", "return;\n  }\n\n  function trackFocus", T),
 ("79 popover blur inside saves", P, "if (next && deps.isInsideFrame?.(next)) return;\n    deps.onLeave?.();\n  }\n\n  function trackFocus", "deps.onLeave?.();\n  }\n\n  function trackFocus", T),
 ("79 emoji press cancelled", P, "if (tag === \"INPUT\") event.stopPropagation?.();\n      else event.preventDefault?.();", "event.preventDefault?.();", T),
 ("79 select enter done", P, "if (event.metaKey || event.ctrlKey) deps.onDone?.();\n      else backToText();", "backToText();", T),
 ("76 select escape cancels", P, "// First Escape returns to the text box; a second one there cancels the editor.\n      event.preventDefault?.();\n      event.stopPropagation?.();", "", T),
]
