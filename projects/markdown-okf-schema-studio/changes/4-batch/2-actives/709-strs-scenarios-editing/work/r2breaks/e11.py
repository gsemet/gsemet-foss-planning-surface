T = ["page/blockReq.requirements.test.ts"]
F = "src/page/features/blockSourceEditor.ts"
E = "src/page/features/blockEditor.ts"
BREAKS = [
 ("no-meta", F, "event.key === \"Enter\" && (event.metaKey || event.ctrlKey)", "event.key === \"Enter\" && event.ctrlKey", T),
 ("plain-enter-finishes", F, "event.key === \"Enter\" && (event.metaKey || event.ctrlKey)", "event.key === \"Enter\"", T),
 ("unchanged-saves", E, "if (final && editedText === edit.originalText && !edit.hasAutosavedChange) {", "if (final && editedText === edit.originalText && edit.hasAutosavedChange) {", T),
 ("final-while-waiting", E, "      edit.finishing = true;\n      edit.status", "      edit.status", T),
]
