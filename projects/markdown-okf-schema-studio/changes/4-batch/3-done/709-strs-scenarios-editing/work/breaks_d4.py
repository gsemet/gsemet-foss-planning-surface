H = "src/core/paste/htmlToMarkdown.ts"
T = ["core/paste/htmlToMarkdown.test", "core/paste/htmlToMarkdown.holes.test"]
BREAKS = [
    ("113S1 markers kept in heading", H, "inline(child, { plain: true })", "inline(child, { plain: false })", T),
    ("113S1 empty heading written", H, 'if (text !== "") blocks.push("#".repeat', 'blocks.push("#".repeat', T),
    ("113S2 no default alt", H, 'alt === "" ? "image" : alt', "alt", T),
    ("113S2 empty link written", H, 'if (text.trim() === "") return "";', "", T),
    ("113S3 unchecked box dropped", H, '"[x] " : "[ ] "', '"[x] " : ""', T),
    ("113S4 no numbered", H, 'ordered: marker !== null && /\\d|[a-zA-Z]/u.test(marker[0].trim()) && marker[0].trim() !== "o",', "ordered: false,", T),
    ("113S4 one indent only", H, '"   ".repeat(Math.max(0, item.level - 1))', '"   ".repeat(Math.min(1, item.level - 1))', T),
    ("113S7 rowspan ignored", H, '&& Number(attr(cell, "rowspan") || 1) <= 1', "", T),
    ("113S7 nested table ignored", H, "&& !cell.childNodes.some(containsTable)));", "));", T),
    ("113S7 header needs th", H, 'lines.splice(1, 0,', 'if (cells[0].every((cell) => cell.tagName === "th")) lines.splice(1, 0,', T),
    ("114S2 title read", H, 'return "[" + text.trim().replace(/\\\\\\n/gu, " ") + "](" + destination(url) + ")";',
     'return "[" + text.trim().replace(/\\\\\\n/gu, " ") + "](" + destination(url) + (attr(node, "title") === "" ? "" : " \'" + attr(node, "title") + "\'") + ")";', T),
    ("114S3 tel refused", H, "mailto:|tel:|", "mailto:|", T),
    ("114S3 ftp accepted", H, "mailto:|tel:|", "mailto:|tel:|ftp:|", T),
]
