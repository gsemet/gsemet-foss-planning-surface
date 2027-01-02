R = "src/core/mapping/blockRange.ts"
BREAKS = [
    ("029 S2 final break", R, "  // A document without a final line break stays without one.\n  const keepsFinalBreak = lines[lines.length - 1].eol !== \"\";", "  const keepsFinalBreak = true;", ["core/mapping/blockRange.test.ts"]),
]
