F = "src/core/mapping/rawCopy.ts"
T = ["core/mapping/rawCopy.test"]
BREAKS = [
    ("057S2", F, "if (open === undefined) return line;", "if (open === undefined || line > 0) return line;", T),
]
