A = ["page/modules/editActions.test.js"]
B = "src/page/modules/blockEditActions.ts"
BREAKS = [
    ("094-s1-split", "src/page/modules/editActionHelpers.ts",
     'const lead = before === "" || before.endsWith("\\n\\n") ? "" : before.endsWith("\\n") ? "\\n" : "\\n\\n";\n  const breaks = (/^\\n*/u.exec(after) ?? [""])[0].length;\n  const trail = after === "" || breaks >= 2 ? "" : breaks === 1 ? "\\n" : "\\n\\n";\n  const first = at + lead.length + Math.max',
     'const lead = before === "" || before.endsWith("\\n\\n") ? "" : before.endsWith("\\n") ? "\\n" : "\\n\\n";\n  const breaks = (/^\\n*/u.exec(after) ?? [""])[0].length;\n  const trail = after === "" || breaks >= 1 ? "" : "\\n\\n";\n  const first = at + lead.length + Math.max', A),
    ("094-s2-lines", B, 'const text = head + "Summary</summary>\\n\\n" + lines.join("\\n") + "\\n\\n</details>";',
     'const text = head + "Summary</summary>\\n\\n" + lines.join(" ") + "\\n\\n</details>";', A),
    ("095-s1-next", B, "highest = Math.max(highest, Number(label[1]));",
     "highest = Math.max(highest, highest + 2);", A),
    ("096-s3-end-line", "src/page/modules/editActionHelpers.ts",
     "export function insertBlockAt(ctx: EditActionContext, body: string, offset: number, length: number): TextEdit {\n  const at = ctx.selectionEnd;",
     "export function insertBlockAt(ctx: EditActionContext, body: string, offset: number, length: number): TextEdit {\n  const at = 0;", A),
    ("096-s4-longest", B, "if (fence) longest = Math.max(longest, fence[1].length);",
     "if (fence && fence[1].length > 3) longest = Math.max(longest, fence[1].length);", A),
    ("096-s5-unknown", B, 'if (type === undefined || (type !== "custom" && !versioned && !ADMONITION_TYPES.includes(type))) return undefined;',
     'if (type === undefined || (type !== "custom" && type !== "NOTE" && !versioned && !ADMONITION_TYPES.includes(type))) return undefined;', A),
    ("096-s3-probe", "src/page/modules/editActionHelpers.ts",
     '? selectionEnd - 1\n      : selectionEnd;\n  const lastBreak', '? selectionEnd\n      : selectionEnd;\n  const lastBreak', A),
]
