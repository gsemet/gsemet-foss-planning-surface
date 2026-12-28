EM = "src/page/features/editMode.ts"
T = ["page/blockReq.requirements.test.ts"]
L = ["page/linkEditModeClick.test.ts"]
BREAKS = [
    ("006#S2 cell", EM, 'const element = cell && cell.closest("table")\n      ? cell', 'const element = cell && cell.closest("table") && !editing\n      ? cell', T),
    ("006#S2 fence", EM, '(mapped.closest("pre") || mapped)', 'mapped', T),
    ("006#S5 card", EM, "if (inLinkThatKeepsItsBehaviour(node)) return undefined;", 'if (node.closest("a")) return undefined;', L),
    ("006#S6 editor link", EM, ' || node.closest("[data-sphinx-preview-block-editor]")', "", L),
    ("007#S1 heading", "src/page/modules/textEditing.ts", "(?:#{1,6}[ \\t]+|", "(?:", ["page/modules/textEditing.test.ts"]),
    ("007#S1 quote", "src/page/modules/textEditing.ts", "i = quote.length;", "i = 0;", ["page/modules/textEditing.test.ts"]),
]
