R = "src/core/mapping/blockRange.ts"
P = "src/page/features/blockMoves.ts"
RT = ["core/mapping/blockRange.test.ts"]
ST = ["session/blockReq.requirements.test.ts"]
SEL = ["page/runtimeBlockSelectionScenarios.test.ts", "page/runtimeBlockSelection.test.ts"]
BREAKS = [
    ("027 S8 frontmatter", "src/core/mapping/blockMove.ts", "return { refused: \"A block cannot be moved into or out of the frontmatter.\" };", "", ["core/mapping/blockMove.test.ts"]),
    ("027 S4 same version", P, "      if (context.revision === pending.version) {\n        setPendingMoveSelection(undefined);\n        return;\n      }\n", "", SEL),
    ("027 S4 age", P, "const MOVE_SELECTION_MAX_AGE = 5000;", "const MOVE_SELECTION_MAX_AGE = 50000;", SEL),
    ("027 S4 count", P, "if (rt.blocks.selectableBlocks().length !== pending.count) return;", "", SEL),
    ("029 S2 touching", R, "end: offsetOfLine(touchesAbove ? last + 1 : next),", "end: offsetOfLine(next),", RT),
    ("029 S2 final break", R, "const keepsFinalBreak = lines[lines.length - 1].eol !== \"\";", "const keepsFinalBreak = true;", RT),
    ("030 S3 trim", R, "  while (lines.length > 0 && isBlank(lines[0])) {", "  while (false) {", RT),
    ("030 S6 blank", R, "  if (block === \"\") {\n    return { refused: \"The clipboard has no text to paste.\" };\n  }\n  if (!Number.isSafeInteger(afterLine)", "  if (!Number.isSafeInteger(afterLine)", ST),
    ("031 S1 offset", "src/session/features/blockEdits.ts", "        sourceStartOffset: source.start,\n        originalText,", "        sourceStartOffset: 0,\n        originalText,", ST),
    ("031 S1 reread", "src/session/features/blockEdits.ts", "|| message.originalText !== edit.originalText\n", "|| message.originalText !== preview.document!.getText().slice(edit.sourceStartOffset, edit.sourceStartOffset + edit.originalText.length)\n", ST),
]
