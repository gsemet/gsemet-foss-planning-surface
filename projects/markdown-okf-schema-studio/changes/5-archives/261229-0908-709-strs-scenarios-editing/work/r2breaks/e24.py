M="src/page/features/blockMoves.ts"
E="src/page/features/blockEditor.ts"
T=["page/runtimeBlockMoves.test.ts"]
BREAKS=[
("select", M, '["INPUT", "TEXTAREA", "SELECT"].includes', '["INPUT", "TEXTAREA"].includes', T),
("properties", M, 'target.closest("[data-sphinx-preview-block-editor], [data-okf-properties]")) return;', 'target.closest("[data-sphinx-preview-block-editor]")) return;', T),
("reading", M, '!direction || !state.editMode || editInFlight(state)', '!direction || editInFlight(state)', T),
("open-editor", M, '!direction || !state.editMode || editInFlight(state) ||', '!direction || !state.editMode ||', T),
("ctrl-meta", M, 'if (!inEditor) return event.ctrlKey || event.metaKey ? undefined : direction;', 'if (!inEditor) return direction;', T),
("repeat-editor", E, '|| event.repeat || rt.blockMoves.inFlight()) return true;', '|| rt.blockMoves.inFlight()) return true;', T),
("flight-editor", E, '|| event.repeat || rt.blockMoves.inFlight()) return true;', '|| event.repeat) return true;', T),
("insertion", E, 'if (edit.selectedCell || edit.insertAfterLine !== undefined || control !== edit.textarea) return true;', 'if (edit.selectedCell || control !== edit.textarea) return true;', T),
("cell", "src/page/features/tableCellEditor.ts", 'if (blockEditor.moveBlockFromEditor(event, input)) return;', '', T),
("last-block", E, 'if (!target || !rt.blockMoves.moveNeighbour(target, direction)) return true;', 'if (!target || !rt.blockMoves.moveNeighbour(target, direction)) return false;', T),
("altgr", M, 'if (event.getModifierState?.("AltGraph") === true) return undefined;', '', T),
("mac", M, 'return (apple ? event.metaKey && !event.ctrlKey : event.ctrlKey && !event.metaKey)', 'return (apple ? event.metaKey || event.ctrlKey : event.ctrlKey && !event.metaKey)', T),
]
