F = "src/page/modules/blockEditActions.ts"
BREAKS = [
    ("081S3 only the first touched line", F,
     'if (existing && existing[1].length === level) return { remove: 0, add: "" };\n    return',
     'if (existing && existing[1].length === level) return { remove: 0, add: "" };\n    if (line.startsWith("b")) return { remove: 0, add: "" };\n    return',
     ["page/modules/editActions.test"]),
]
