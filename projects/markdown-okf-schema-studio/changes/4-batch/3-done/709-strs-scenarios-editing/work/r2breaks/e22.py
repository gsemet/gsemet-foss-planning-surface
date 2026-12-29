M="src/core/mapping/blockMove.ts"
R="src/core/mapping/blockRange.ts"
T=["core/mapping/blockMove.test.ts","core/mapping/blockRange.test.ts","core/edits/sourceEdits.test.ts","session/blockReq.requirements.test.ts"]
BREAKS=[
("move-blank-edge-reason", M, 'blockB[blockB.length - 1]!].some(isBlank)) {\n    return { refused: OUT_OF_DATE };', 'blockB[blockB.length - 1]!].some(isBlank)) {\n    return { refused: "x" };', T),
("move-frontmatter", M, 'if (frontmatter && first.line <= splitLines', 'if (frontmatter && first.line < 0 * splitLines', T),
("copy-frontmatter", R, 'if (line <= frontmatterLineCount(text)) {', 'if (line <= 0) {', T),
("separator-reason", M, '(a comment or a link definition) prevents', 'prevents', T),
("span-bounds-reason", R, 'return { refused: OUT_OF_DATE };\n  }\n  if (line <= frontmatterLineCount', 'return { refused: "x" };\n  }\n  if (line <= frontmatterLineCount', T),
("paste-past-end", R, 'if (afterLine > lines.length) {\n      return { refused: OUT_OF_DATE };', 'if (afterLine > lines.length) {\n      return { refused: "x" };', T),
("version-not-box", "src/core/mapping/boxFirstBlock.ts", 'if (!callout && !admonition && !version && name !== "dropdown") return undefined;', 'if (!callout && !admonition && name !== "dropdown") return undefined;', ["session/boxBlockSourceLines.test.ts"]),
]
