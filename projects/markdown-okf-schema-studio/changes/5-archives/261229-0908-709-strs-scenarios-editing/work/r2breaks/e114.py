M = "src/core/paste/htmlToMarkdown.ts"
T = ["core/paste/htmlToMarkdown.test.js"]
BREAKS = [
    ("114-s2 start ignored", M, 'Number.parseInt(attr(list, "start"), 10);', 'Number.parseInt("", 10);', T),
    ("114-s2 colspan ignored", M, 'Number(attr(cell, "colspan") || 1) <= 1 && ', "", T),
    ("114-s2 rowspan ignored", M, 'Number(attr(cell, "rowspan") || 1) <= 1\n    && ', "", T),
    ("114-s2 checked ignored", M, 'entry.name === "checked") ? "[x] "', 'entry.name === "selected") ? "[x] "', T),
    ("114-s2 title leaks", M, 'return "[" + text.trim().replace(/\\\\\\n/gu, " ") + "](" + destination(url) + ")";', 'return "[" + text.trim() + "](" + destination(url) + attr(node, "title") + ")";', T),
]
