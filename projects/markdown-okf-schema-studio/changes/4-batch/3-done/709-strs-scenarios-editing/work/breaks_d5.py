H = "src/core/paste/htmlToMarkdown.ts"
T = ["core/paste/htmlToMarkdown.test", "core/paste/htmlToMarkdown.holes.test"]
BREAKS = [
    ("114S1 media kept", H, '"canvas", "audio", "video"]', '"canvas"]', T),
    ("114S1 hidden attribute kept", H, 'return element.attrs.some((entry) => entry.name === "hidden")\n    ||', "return", T),
    ("113S6 empty quote written", H, 'if (inner !== "") blocks.push(inner', 'blocks.push(inner', T),
    ("113S8 list marker not escaped", H, '.replace(/^(\\s*)([>+-])(\\s)/u, "$1\\\\$2$3")', "", T),
]
