BM = "src/page/features/blockMoves.ts"
T = "page/runtimeBlockMoves.test.ts"
BREAKS = [
 ("017S3", "src/page/features/insertPoints.ts", "button.textContent = label;", 'button.textContent = label === "+" ? "" : label;', [T]),
 ("020S6", BM, """        if (postBlockMove(move.block, neighbour, spec.direction)) {
          point.setAttribute("data-sphinx-move-pending", "true");
        }""", """        if (postBlockMove(move.block, neighbour, spec.direction)) {
        }""", [T]),
 ("020S10", BM, 'points.forEach((candidate) => candidate.removeAttribute("data-sphinx-move-pending"));', "", [T]),
 ("024S4", BM, "block.focus?.({ preventScroll: true });", "", [T]),
 ("018S6", "src/core/mapping/insertion.ts", """.replace(/\\r\\n|\\n|\\r/gu, plan.lineEnding).replace(/(?:\\r\\n|\\n|\\r)+$/u, "");""", """.replace(/\\r\\n|\\n|\\r/gu, plan.lineEnding);""", ["core/mapping/insertion.test.ts"]),
 ("019S4", "src/page/features/blockEditor.ts", 'renderedTarget.setAttribute("data-sphinx-preview-editing", "true");', "", ["page/runtimeBlockEditor.test.ts"]),
 ("021S2", "src/core/mapping/blockMove.ts", "const newSeparator = separator.length > 0 ? separator :", "const newSeparator = separator.length > 0 ? separator.slice(0, 1) :", ["core/mapping/blockMove.test.ts"]),
 ("023S9", "src/core/edits/sourceEdits.ts", """  return afterLine > 0 && afterLine <= lines.count && insideIncludeDirective(lines, afterLine)
    ? { refused: PASTE_NEXT_TO_INCLUDED }""", """  return afterLine < 0
    ? { refused: PASTE_NEXT_TO_INCLUDED }""", ["session/blockReq.requirements.test.ts"]),
]
