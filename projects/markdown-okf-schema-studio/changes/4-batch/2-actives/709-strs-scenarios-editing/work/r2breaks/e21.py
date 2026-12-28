F="src/core/mapping/blockMove.ts"
T=["core/mapping/blockMove.test.js","core/edits/sourceEdits.test.js"]
T=["core/mapping/blockMove.test.ts","core/edits/sourceEdits.test.ts"]
BREAKS=[
("crlf-added", F, 'const eolA = blockA[blockA.length - 1].eol;', 'const eolA = "\\n" as string;', T),
("inner-eol", F, 'index === blockB.length - 1 ? { ...line, eol: eolA } : line));', 'index === blockB.length - 1 ? { ...line, eol: eolA } : { ...line, eol: "\\n" }));', T),
("no-separator", F, 'separator.length > 0 ? separator : [{ text: emptyLine, eol: eolA }]', 'separator', T),
("glued-after", F, 'if (after && !isBlank(after)) {', 'if (after && after.text === "never") {', T),
("blank-range", F, 'blockB[blockB.length - 1]!].some(isBlank)) {', 'blockB[blockB.length - 1]!].some(() => false)) {', T),
]
