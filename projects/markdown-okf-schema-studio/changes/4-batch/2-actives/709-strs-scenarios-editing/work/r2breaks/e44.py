F="src/page/features/blockSourceEditor.ts"; T=["page/runtimeCardOptionEnter.test.ts"]
BREAKS=[
 ("cmd-enter-single", F, 'event.key === "Enter" && (event.metaKey || event.ctrlKey)) {', 'event.key === "Enter" && (event.metaKey || event.ctrlKey) && !edit.singleLine) {', T),
 ("composition-saves", F, '!event.shiftKey && !event.altKey && !event.metaKey && !event.ctrlKey\n        && !event.isComposing\n      ) {\n        // Enter in the alt', '!event.shiftKey && !event.altKey && !event.metaKey && !event.ctrlKey\n      ) {\n        // Enter in the alt', T),
 ("alt-saves", F, 'if (afterImage !== undefined) {', 'if (afterImage !== undefined && !edit.singleLine) {', T),
 ("picker-enter-dead", "src/page/modules/editPalettePopovers.ts", 'if (fromField && event.key === "Enter") {', 'if (fromField && event.key === "NotEnter") {', T),
]
