A = ["page/modules/editActions.test.js"]
BREAKS = [
    ("092-s1-date", "src/page/modules/inlineEditActions.ts",
     "createdAt: new Date().toISOString()", "createdAt: new Date(0).toISOString()", A),
    ("092-s3-control", "src/core/comments/inlineThread.ts",
     'const cleaned = author.replace(/[\\u0000-\\u001f\\u007f]/gu, " ")', 'const cleaned = author', A),
    ("092-s5-html-end", "src/page/modules/inlineEditActions.ts",
     "|\\n[ \\t]*[|<][^\\n]*$/u", "|\\n[ \\t]*[|][^\\n]*$/u", A),
    ("092-s8-off", "src/page/modules/editActions.ts",
     "const made = commentsOff?.() ? undefined : insertThread(ctx, threadAuthor);",
     "const made = insertThread(ctx, threadAuthor);", A),
]
