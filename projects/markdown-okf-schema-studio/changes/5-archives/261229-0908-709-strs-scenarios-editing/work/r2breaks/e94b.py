A = ["page/modules/editActions.test.js"]
BREAKS = [
    ("096-s4-longest", "src/page/modules/blockEditActions.ts",
     "if (fence) longest = Math.max(longest, fence[1].length);\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + (versioned",
     "if (fence && fence[1].length > 3) longest = Math.max(longest, fence[1].length);\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + (versioned", A),
]
