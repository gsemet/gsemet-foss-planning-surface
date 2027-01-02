N=["session/blockRangeGuard.test.ts"]
F="src/core/mapping/blockRange.ts"
BREAKS=[
 ("inner-blank-refused", F, "if (endLine > lines.length || isBlank(lines[line - 1].text)) {", "if (endLine > lines.length || lines.slice(line - 1, endLine - 1).some((l) => isBlank(l.text))) {", N),
 ("last-blank-refused", F, "isBlank(lines[line - 1].text)) {", "isBlank(lines[line - 1].text) || isBlank(lines[endLine - 1].text)) {", N),
]
