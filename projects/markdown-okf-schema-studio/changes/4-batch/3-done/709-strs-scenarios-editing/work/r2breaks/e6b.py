EM = "src/page/features/editMode.ts"
TE = "src/page/modules/textEditing.ts"
L = ["page/linkEditModeClick.test.ts"]
C = ["page/modules/textEditing.test.ts"]
START = 'if (node.closest("[data-okf-properties]") || node.closest("[data-sphinx-preview-block-editor]")\n'
REST = """      || node.closest(".myst-tab-list")) {
      return undefined;
    }
    // A link inside a block is outlined like the rest of the block, since a plain click there edits
    // it (CR 217); a link whose click keeps its own behaviour (comment thread, ...) is not.
    if (inLinkThatKeepsItsBehaviour(node)) return undefined;"""
BREAKS = [
    ("006#S6 editor link", EM, START + REST,
     'if (node.closest("[data-okf-properties]")\n' + REST.replace("if (inLinkThatKeepsItsBehaviour(node)) return undefined;", ""), L),
    ("007#S1 heading", TE, "(?:#{1,6}[ \\t]+|", "(?:", C),
    ("007#S1 list", TE, "|(?:[-*+]|\\d{1,9}[.)])[ \\t]+(?:\\[[ xX]\\][ \\t]+)?)", ")", C),
    ("007#S1 quote", TE, "i = quote.length;", "i = 0;", C),
    ("007#S1 target", TE, 'line.charAt(i + 1) === "("', 'line.charAt(i + 1) === "<"', C),
    ("007#S1 emphasis", TE, '"*_`~[]".includes(char)', '"[]".includes(char)', C),
]
