B = "src/page/modules/blockEditActions.ts"
I = "src/page/modules/inlineEditActions.ts"
P = "src/page/modules/editPalette.ts"
C = "src/core/palette/paletteActions.ts"
E = "page/modules/editPalette.test"
A = "page/modules/editActions.test"
BREAKS = [
    ("093S2 caret not moved by the new type", B,
     "position >= existing.end ? position + delta : position > existing.start", "position >= existing.end ? position : position > existing.start", [E, A]),
    ("093S4 list not pulled back", P, "const at = Number.isFinite(room) && room > 0 ? Math.min(left, room) : left;", "const at = left;", [E]),
    ("093S4 no caret list at the left edge", P, "const left = caretRect && barRect ? caretRect.left - barRect.left : button.offsetLeft;",
     "const left = caretRect && barRect ? caretRect.left - barRect.left : 0;", [E]),
    ("095S2 named labels counted", B, "for (const label of ctx.value.matchAll(/\\[\\^(\\d+)\\]/gu)) highest = Math.max(highest, Number(label[1]));",
     "highest = new Set(ctx.value.match(/\\[\\^[^\\]]+\\]:/gu)).size;", [A]),
    ("096S1 See also label", C, "label: type === \"seealso\" ? \"See also\" : type.charAt(0).toUpperCase() + type.slice(1),",
     "label: type.charAt(0).toUpperCase() + type.slice(1),", [E]),
    ("096S4 colons inside a line are a fence", B,
     "    for (const line of lines) {\n      const fence = /^\\s*(:{3,})/u.exec(line);\n      if (fence) longest = Math.max(longest, fence[1].length);\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + (versioned",
     "    for (const line of lines) {\n      const fence = /(:{3,})/u.exec(line);\n      if (fence) longest = Math.max(longest, fence[1].length);\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + (versioned", [A]),
    ("098S1 math title", C, "title: \"Math (choose inline, display or aligned)\",", "title: \"Math\",", [E]),
    ("099S3 blank lines not skipped", I, "const lead = (/^(?:[ \\t]*\\n)*/u.exec(ctx.value) ?? [\"\"])[0].length;", "const lead = 0;", [A]),
]
