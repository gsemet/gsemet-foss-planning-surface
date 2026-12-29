L = "src/page/modules/linkEditActions.ts"
P = "src/page/modules/linkPanel.ts"
U = ["page/modules/linkEditActions.test.js"]
BREAKS = [
  ("more than brackets escaped", L, 'text.trim()).replace(/([[\\]])/gu, "\\\\$1");', 'text.trim()).replace(/([[\\]*])/gu, "\\\\$1");', U),
  ("read back keeps backslashes", L, 'const text = match[1].replace(/\\\\([[\\]])/gu, "$1");\n    return match[3]', 'const text = match[1];\n    return match[3]', U),
  ("a<b wrapped", L, "const written = /\\s/u.test(target)", 'const written = /\\s|%3C/u.test(target)', U),
  ("unbalanced left as typed", L, " || !balanced || depth !== 0 ?", " ?", U),
  ("not trimmed", L, 'const target = url.trim().replace', 'const target = url.replace', U),
  ("caret inside parentheses", L, "(target === \"\" ? 0 : written.length + 1", "(target === \"\" ? 0 : written.length", U),
  ("image taken for a link", L, 'if (start > 0 && value.charAt(start - 1) === "!") continue;\n    const inside = collapsed\n      ? selectionStart > start && selectionStart < end\n      : selectionStart >= start && selectionEnd <= end;\n    if (!inside) continue;\n    const target', 'const inside = collapsed\n      ? selectionStart > start && selectionStart < end\n      : selectionStart >= start && selectionEnd <= end;\n    if (!inside) continue;\n    const target', U),
  ("unresolved reference taken", L, "if (!found) continue;", 'if (!found) return { text: match[1], url: "", start, end };', U),
  ("Enter in Text ignored", P, "(stop === textInput || stop === urlInput)", "(stop === urlInput)", ["page/runtimeLinkPanel.test.js"]),
]
