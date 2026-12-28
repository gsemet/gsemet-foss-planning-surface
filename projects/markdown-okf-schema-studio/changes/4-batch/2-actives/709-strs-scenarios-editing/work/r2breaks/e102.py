S = ["session/paletteReq.requirements.test.js"]
A = ["page/modules/editActions.test.js"]
R = ["page/runtimePaletteActions.test.js"]
H = "src/session/features/hostRequests.ts"
I = "src/page/modules/inlineEditActions.ts"
BREAKS = [
    ("102-s2-label", H, 'openLabel: "Link document",', 'openLabel: "Link",', S),
    ("102-s2-filters", H, 'filters: { Markdown: ["md", "markdown"] },\n      openLabel: "Link document",',
     'filters: { Markdown: ["md"] },\n      openLabel: "Link document",', S),
    ("102-s3-cancel-answer", H, 'this.postHostResult(preview, message, { ok: true, cancelled: true });\n        return;\n      }\n      const reference',
     'this.postHostResult(preview, message, { ok: false });\n        return;\n      }\n      const reference', S),
    ("102-s3-focus", "src/page/modules/editPalette.ts",
     "if (value === undefined) deps.getControl().focus({ preventScroll: true });\n        else {\n          run(action, value);",
     "if (value === undefined) return;\n        else {\n          run(action, value);", R),
    ("102-s5-angle", I, "value.length <= 200 && !/[`<>\\r\\n]/u.test(value);",
     "value.length <= 200 && !/[`\\r\\n]/u.test(value);", A),
]
