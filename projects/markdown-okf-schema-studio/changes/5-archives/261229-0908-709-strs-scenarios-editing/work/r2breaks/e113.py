M = "src/core/paste/htmlToMarkdown.ts"
T = ["core/paste/htmlToMarkdown.test.js", "core/paste/htmlToMarkdown.holes.test.js", "core/paste/paletteReq.requirements.test.js"]
BREAKS = [
    ("113-s1 strong not bold", M, 'tag === "strong" || tag === "b" ?', 'tag === "b" ?', T),
    ("113-s1 i not italic", M, 'tag === "em" || tag === "i" ||', 'tag === "em" ||', T),
    ("113-s1 del not struck", M, 'tag === "del" || tag === "s" || tag === "strike" ||', 'tag === "s" ||', T),
    ("113-s5 lang class", M, "(?:language|lang|highlight-source|highlight-text)-", "(?:language)-", T),
    ("113-s5 fence length", M, "Math.max(max, run.length + 1), 0));", "Math.max(max, run.length), 0));", T),
    ("113-s5 span run", M, "run.length), 0) + 1;", "run.length), 0);", T),
    ("113-s5 kbd not code", M, 'case "kbd":\n', "", T),
    ("113-s5 consolas", M, "monospace|consolas|menlo|courier", "monospace|menlo", T),
    ("113-s5 collapse back", M, '.join("\\n\\n").trim();\n}', '.join("\\n\\n").replace(/\\n{3,}/gu, "\\n\\n").trim();\n}', T),
    ("113-s6 quote paragraphs only", M, 'const inner = convertBlocks(node.childNodes).join("\\n\\n");', 'const inner = convertBlocks(node.childNodes.filter((child) => isElement(child) && child.tagName === "p")).join("\\n\\n");', T),
]
